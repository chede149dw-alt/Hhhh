// TÉO · LOBISOMEM v3 (dez/2026: pernas de lobo, juba longa, rabo e juba balançando, postura de predador, ataques) — forma fera completa (série VALDOR), refeito no nível profissional das referências do autor
// (referencias/nova/personagens/lobisomem-ref-01..05): tronco em V com ombros enormes, peito e abdômen desenhados,
// juba selvagem caindo nos ombros, focinho comprido, braços grossos com pelo espetado, mãos de garra,
// jaqueta verde do Téo amarrada na cintura, calça larga rasgada, faixas de couro e patas de lobo com garras pretas.
// Pelo ruivo (cor do cabelo do Téo) com listras escuras e frente clara.
// criarTeoLobisomem(opcoes, vista)  vista: 'frente' | 'tq' | 'perfil' | 'costas'  (tq/perfil olham para a direita)
(function () {
  const P = (fn) => { const p = new Path2D(); fn(p); return p; };
  const tom = (b, s, l) => ({ base: b, sombra: s, luz: l || b });
  const PELO = tom('#D9622B', '#9A3815', '#F2884A'), PELO2 = tom('#B84A1E', '#7A2A10', '#D8683A');
  const LISTRA = '#3E140A', CREME = tom('#F4E6D0', '#CDB497', '#FFF8EC'), VERDE = tom('#3F7A55', '#24503A', '#5A9A6E');
  const CALCA = tom('#A88D62', '#6F5A3A', '#C6AD80'), CALCA2 = tom('#937A52', '#5E4B30');
  const COURO = tom('#5A3B26', '#33221A', '#7A5238'), METAL = tom('#C9A24A', '#8A6A2A', '#F0D27A');
  const GARRA = tom('#231917', '#0A0605', '#5A4A44'), NARIZ = tom('#1A110E', '#050302', '#4A3A34');
  const DENTE = tom('#FBF6EA', '#D8CDB8');
  const MUSC = 'rgba(105,32,10,0.55)', MUSC_C = 'rgba(150,108,70,0.6)', BRILHO = 'rgba(255,240,220,0.35)';
  const A = 8.4, HIP = 4.35;

  // forma simétrica: meia = [[x0,y0], seg, seg...]; seg = [x,y] (reta) ou [cx,cy,x,y] (curva). Começa e termina em x = 0.
  function simetrico(meia, dx = 0) {
    return P((p) => {
      const nos = [meia[0]]; p.moveTo(meia[0][0] + dx, meia[0][1]);
      for (const sg of meia.slice(1)) { if (sg.length === 2) p.lineTo(sg[0] + dx, sg[1]); else p.quadraticCurveTo(sg[0] + dx, sg[1], sg[2] + dx, sg[3]); nos.push(sg.slice(-2)); }
      for (let i = meia.length - 1; i >= 1; i--) { const sg = meia[i], ant = nos[i - 1]; if (sg.length === 2) p.lineTo(-ant[0] + dx, ant[1]); else p.quadraticCurveTo(-sg[0] + dx, sg[1], -ant[0] + dx, ant[1]); }
      p.closePath();
    });
  }
  // borda de pelo com pontas curvas entre dois pontos (n pontas; dir = lado para onde as pontas apontam)
  function franja(p, x0, y0, x1, y1, n, amp, dir = 1, cai = 0.35) {
    const dx = x1 - x0, dy = y1 - y0, L = Math.hypot(dx, dy) || 1, nx = (-dy / L) * dir, ny = (dx / L) * dir;
    for (let i = 0; i < n; i++) {
      const a = i / n, b = (i + 1) / n, m = (a + b) / 2, k = amp * (0.75 + 0.25 * (((i * 7) % 5) / 4));
      const tx = x0 + dx * m + nx * k + (dx / L) * k * cai, ty = y0 + dy * m + ny * k + (dy / L) * k * cai;
      p.quadraticCurveTo(x0 + dx * (a + 0.12 / n), y0 + dy * (a + 0.12 / n), tx, ty);
      p.quadraticCurveTo(x0 + dx * (m + 0.1 / n), y0 + dy * (m + 0.1 / n), x0 + dx * b, y0 + dy * b);
    }
  }
  // tufo de pelo (mechas pontudas) em volta de (x,y), virado no ângulo ang
  function tufo(pc, x, y, w, h, n, cor, ang = 0, sombra = 0.06) {
    const ca = Math.cos(ang), sa = Math.sin(ang), R = (px, py) => [x + px * ca - py * sa, y + px * sa + py * ca];
    pc.peca(P((p) => {
      p.moveTo(...R(-w / 2, 0));
      for (let i = 0; i < n; i++) { const a = -w / 2 + (w * (i + 0.5)) / n, hh = h * (0.7 + 0.3 * (((i * 5) % 3) / 2)); p.quadraticCurveTo(...R(a - (w / n) * 0.45, -hh * 0.45), ...R(a + (w / n) * 0.15, -hh)); p.quadraticCurveTo(...R(a + (w / n) * 0.1, -hh * 0.3), ...R(a + w / n / 2, 0)); }
      p.closePath();
    }), cor, { sombra });
  }
  // listra escura em forma de chama
  const listra = (pc, x, y, w, h, ang = 0) => pc.preencher(P((p) => { const ca = Math.cos(ang), sa = Math.sin(ang), R = (a, b) => [x + a * ca - b * sa, y + a * sa + b * ca]; p.moveTo(...R(0, 0)); p.quadraticCurveTo(...R(w * 0.55, h * 0.15), ...R(w, h)); p.quadraticCurveTo(...R(w * 0.35, h * 0.55), ...R(0, h * 0.42)); p.closePath(); }), LISTRA);
  // rabo: espinha em curva (b0 → b2, controle b1), largura máxima wmax, pelo nas bordas e ponta clara em pincel
  function rabo(pc, b0, b1, b2, wmax) {
    const N = 30, pt = (t) => [(1 - t) * (1 - t) * b0[0] + 2 * (1 - t) * t * b1[0] + t * t * b2[0], (1 - t) * (1 - t) * b0[1] + 2 * (1 - t) * t * b1[1] + t * t * b2[1]];
    const W = (t) => wmax * (0.42 + 0.58 * Math.sin(Math.PI * (0.12 + 0.7 * t))) * (t > 0.78 ? ((1 - t) / 0.22) * 0.75 + 0.25 : 1);
    const dir = (t) => { const [a, b] = pt(Math.max(0, t - 0.01)), [c, d] = pt(Math.min(1, t + 0.01)); const L = Math.hypot(c - a, d - b) || 1; return [(c - a) / L, (d - b) / L]; };
    const E = [], D = [];
    for (let i = 0; i <= N; i++) {
      const t = i / N, [x, y] = pt(t), [ux, uy] = dir(t), w = W(t), j = i % 3 === 1 ? 1.12 : i % 3 === 2 ? 0.97 : 1.0;
      E.push([x - uy * w * j + ux * w * 0.15 * (i % 3 === 1), y + ux * w * j + uy * w * 0.15 * (i % 3 === 1)]);
      D.push([x + uy * w * (2 - j) , y - ux * w * (2 - j)]);
    }
    const [tx, ty] = pt(1), [ux, uy] = dir(1), ponta = [tx + ux * wmax * 0.9, ty + uy * wmax * 0.9];
    const forma = P((p) => {
      p.moveTo(...E[0]);
      for (let i = 1; i <= N; i++) { const [a, b] = E[i - 1], [c, d] = E[i]; p.quadraticCurveTo(a, b, (a + c) / 2, (b + d) / 2); }
      p.quadraticCurveTo(...E[N], ...ponta); p.quadraticCurveTo(...D[N], (D[N][0] + D[N - 1][0]) / 2, (D[N][1] + D[N - 1][1]) / 2);
      for (let i = N - 1; i >= 1; i--) { const [a, b] = D[i], [c, d] = D[i - 1]; p.quadraticCurveTo(a, b, (a + c) / 2, (b + d) / 2); }
      p.lineTo(...D[0]); p.closePath();
    });
    pc.peca(forma, PELO, { sombra: 0.22 });
    pc.ctx.save(); pc.ctx.clip(forma);
    for (let i = 0; i < 4; i++) { const t = 0.16 + i * 0.15, [x, y] = pt(t), [vx, vy] = dir(t), w = W(t); pc.preencher(P((p) => { p.moveTo(x - vy * w * 1.1, y + vx * w * 1.1); p.quadraticCurveTo(x + vx * 0.12, y + vy * 0.12, x + vy * w * 0.2 + vx * 0.2, y - vx * w * 0.2 + vy * 0.2); p.quadraticCurveTo(x - vy * w * 0.5 + vx * 0.05, y + vx * w * 0.5 + vy * 0.05, x - vy * w * 1.1 + vx * 0.08, y + vx * w * 1.1 + vy * 0.08); p.closePath(); }), LISTRA); }
    const k0 = Math.round(N * 0.8);
    pc.peca(P((p) => { p.moveTo(...E[k0]); for (let i = k0 + 1; i <= N; i++) p.lineTo(...E[i]); p.lineTo(...ponta); for (let i = N; i >= k0; i--) p.lineTo(...D[i]); const [mx, my] = pt(0.8); franja(p, D[k0][0], D[k0][1], E[k0][0], E[k0][1], 4, wmax * 0.35, -1, 0); p.closePath(); }), CREME, { sombra: 0.14, contorno: false });
    pc.linha(P((p) => { for (let i = 0; i < 9; i++) { const t = 0.08 + i * 0.09, [x, y] = pt(t), [x2, y2] = pt(t + 0.07), [vx, vy] = dir(t), o = ((i % 3) - 1) * W(t) * 0.45; p.moveTo(x - vy * o, y + vx * o); p.quadraticCurveTo((x + x2) / 2 - vy * o * 1.3, (y + y2) / 2 + vx * o * 1.3, x2 - vy * o, y2 + vx * o); } }), pc.interno, 'rgba(110,35,12,0.45)');
    pc.ctx.restore();
  }

  // Poses da fera v3: postura de predador (joelhos dobrados, pernas de lobo, ombros para frente, garras abertas).
  // Chaves extras lidas pelo desenho: _cauda (graus, balanço do rabo), _juba (graus, balanço da juba), _garras (0..1 abre os dedos).
  window.TEO_LOBISOMEM_POSES = {
    parado: { vista: 'frente', expressao: 'raiva', angulos: { cabeca: 4, braco_d: 16, antebraco_d: -20, mao_d: -8, braco_e: -16, antebraco_e: 20, mao_e: 8, coxa_d: 9, canela_d: -5, pe_d: -3, coxa_e: -9, canela_e: 5, pe_e: 3, _desloca: [0, 0.05] } },
    garras: { vista: 'frente', expressao: 'raiva', angulos: { cabeca: 8, tronco: 0, braco_d: 32, antebraco_d: -38, mao_d: -16, braco_e: -32, antebraco_e: 38, mao_e: 16, coxa_d: 15, canela_d: -9, pe_d: -5, coxa_e: -15, canela_e: 9, pe_e: 5, _garras: 1, _desloca: [0, 0.16] } },
    rugindo: { vista: 'frente', expressao: 'rugido', angulos: { cabeca: -6, braco_d: 58, antebraco_d: -44, mao_d: -18, braco_e: -58, antebraco_e: 44, mao_e: 18, coxa_d: 17, canela_d: -10, pe_d: -6, coxa_e: -17, canela_e: 10, pe_e: 6, _garras: 1, _desloca: [0, 0.2] } },
    tq: { vista: 'tq', expressao: 'raiva', angulos: { tronco: 10, cabeca: -9, braco_d: -16, antebraco_d: -38, mao_d: -10, braco_e: 10, antebraco_e: -32, mao_e: -8, coxa_d: -24, canela_d: 50, pe_d: -34, coxa_e: 12, canela_e: 30, pe_e: -40, _desloca: [0, 0.28] } },
    perfil: { vista: 'perfil', expressao: 'raiva', angulos: { tronco: 16, cabeca: -15, braco_d: -24, antebraco_d: -46, mao_d: -12, braco_e: 8, antebraco_e: -38, mao_e: -10, coxa_d: -28, canela_d: 58, pe_d: -40, coxa_e: 14, canela_e: 32, pe_e: -44, _desloca: [0, 0.32] } },
    bote: { vista: 'perfil', expressao: 'rugido', angulos: { tronco: 42, cabeca: -34, braco_d: -118, antebraco_d: -14, mao_d: -10, braco_e: -96, antebraco_e: -26, coxa_d: -40, canela_d: 20, pe_d: 30, coxa_e: 46, canela_e: 22, pe_e: 34, _garras: 1, _cauda: 18, _desloca: [0, -0.4] } },
    costas: { vista: 'costas', expressao: 'raiva', angulos: { braco_d: -16, antebraco_d: 18, braco_e: 16, antebraco_e: -18, coxa_d: -9, canela_d: 5, coxa_e: 9, canela_e: -5, _desloca: [0, 0.05] } },
  };
  window.TEO_LOBISOMEM_EXPR = { ...window.EXPRESSOES_PADRAO, rugido: { olhar: [0, 0], palpebra: 0.1, pupila: 1, sobrancelha: { y: 0, ang: -20 }, boca: { tipo: 'aberta', abertura: 0.12 } } };

  window.criarTeoLobisomem = (opcoes = {}, vista = 'frente') => {
    const frente = vista === 'frente', costas = vista === 'costas', perfil = vista === 'perfil', tq = vista === 'tq', lado = tq || perfil;
    const LB = 1.2, LA = 1.15, LC = 1.3, LK = 1.3, LM = 0.95;
    const abertura = (rig) => { const ex = rig.expressao || {}; if (ex.boca && ex.boca.tipo === 'aberta') return Math.min(1, (ex.boca.abertura || 0.06) / 0.12); if (ex.boca && ex.boca.tipo === 'grito') return 0.45; return 0.15; };

    // ================= TRONCO (v3: V largo, ombros enormes, peitoral de pelo claro com franja, barriga com gomos) =================
    const BARRIGA = tom('#F4C8A0', '#D49A70', '#FFE6CC');
    const TORSO = [[0, -2.66], [0.42, -2.68, 0.8, -2.52], [1.24, -2.5, 1.38, -2.06], [1.46, -1.72, 1.2, -1.5], [1.1, -1.08], [0.98, -0.6, 0.64, -0.36], [0.58, -0.12, 0.7, 0.1], [0, 0.1]];
    function peitoFrente(pc, dx) {
      return P((p) => { p.moveTo(dx - 0.66, -2.6); p.quadraticCurveTo(dx, -2.74, dx + 0.66, -2.6); p.quadraticCurveTo(dx + 0.98, -2.3, dx + 0.88, -1.92); franja(p, dx + 0.88, -1.92, dx, -1.42, 5, 0.17, -1, 0.3); franja(p, dx, -1.42, dx - 0.88, -1.92, 5, 0.17, -1, 0.3); p.quadraticCurveTo(dx - 0.98, -2.3, dx - 0.66, -2.6); p.closePath(); });
    }
    function troncoFrente(pc, dx = 0, k = 1) {
      const corpo = simetrico(TORSO);
      pc.ctx.save(); pc.ctx.scale(k, 1);
      pc.peca(corpo, PELO, { sombra: 0.24 });
      pc.ctx.save(); pc.ctx.clip(corpo);
      for (const s of [-1, 1]) for (let i = 0; i < 4; i++) listra(pc, s * 1.22, -1.75 + i * 0.32, -s * 0.46, 0.15, s * 0.18);
      if (costas) {
        pc.linha(P((p) => { p.moveTo(0, -2.55); p.quadraticCurveTo(0.02, -1.3, 0, 0.05); }), pc.interno * 1.4, MUSC);
        for (const s of [-1, 1]) pc.linha(P((p) => { p.moveTo(s * 0.2, -2.3); p.quadraticCurveTo(s * 0.7, -2.25, s * 0.82, -1.75); p.quadraticCurveTo(s * 0.55, -1.62, s * 0.24, -1.82); p.moveTo(s * 1.0, -1.42); p.quadraticCurveTo(s * 0.55, -1.0, s * 0.2, -0.42); }), pc.interno * 1.2, MUSC);
        for (let i = 0; i < 4; i++) listra(pc, -0.25 + (i % 2) * 0.5, -2.2 + i * 0.4, (i % 2 ? -1 : 1) * 0.3, 0.12, 0);
      } else {
        // barriga clara com gomos
        const bar = P((p) => { p.moveTo(dx - 0.46, -1.62); p.quadraticCurveTo(dx, -1.7, dx + 0.46, -1.62); p.quadraticCurveTo(dx + 0.56, -0.7, dx + 0.36, 0.1); p.lineTo(dx - 0.36, 0.1); p.quadraticCurveTo(dx - 0.56, -0.7, dx - 0.44, -1.4); p.closePath(); });
        pc.peca(bar, BARRIGA, { sombra: 0.14, contorno: false });
        for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { const y = -1.12 + i * 0.32; pc.preencher(P((p) => { p.moveTo(dx + s * 0.04, y - 0.1); p.quadraticCurveTo(dx + s * 0.3, y - 0.14, dx + s * 0.34, y + 0.02); p.quadraticCurveTo(dx + s * 0.24, y + 0.12, dx + s * 0.05, y + 0.12); p.closePath(); }), 'rgba(255,240,220,0.35)'); pc.linha(P((p) => { p.moveTo(dx + s * 0.05, y + 0.14); p.quadraticCurveTo(dx + s * 0.2, y + 0.18, dx + s * 0.34, y + 0.1); }), pc.interno * 1.1, MUSC_C); }
        pc.linha(P((p) => { p.moveTo(dx, -1.3); p.lineTo(dx, 0.0); }), pc.interno * 1.1, MUSC_C);
        // oblíquos e serrátil no pelo do lado
        for (const s of [-1, 1]) pc.linha(P((p) => { p.moveTo(dx + s * 0.62, -1.5); p.quadraticCurveTo(dx + s * 0.62, -0.8, dx + s * 0.44, -0.2); for (let i = 0; i < 3; i++) { const y = -1.45 + i * 0.16; p.moveTo(dx + s * 1.0, y); p.quadraticCurveTo(dx + s * 0.9, y + 0.04, dx + s * 0.8, y + 0.1); } }), pc.interno * 1.1, MUSC);
        // peitoral de pelo claro (franja embaixo) com mechas
        const pt = peitoFrente(pc, dx);
        pc.peca(pt, CREME, { sombra: 0.16 });
        pc.ctx.save(); pc.ctx.clip(pt);
        for (const s of [-1, 1]) { pc.preencher(P((p) => { p.moveTo(dx + s * 0.05, -1.86); p.quadraticCurveTo(dx + s * 0.5, -1.76, dx + s * 0.92, -2.02); p.lineTo(dx + s * 0.92, -1.76); p.quadraticCurveTo(dx + s * 0.5, -1.5, dx + s * 0.05, -1.6); p.closePath(); }), 'rgba(160,110,70,0.22)');
          for (let i = 0; i < 4; i++) pc.linha(P((p) => { const x0 = dx + s * (0.12 + i * 0.18), y0 = -2.45 + i * 0.05; p.moveTo(x0, y0); p.quadraticCurveTo(x0 + s * 0.1, y0 + 0.3, x0 + s * 0.05, y0 + 0.55); }), pc.interno * 1.1, MUSC_C);
          pc.linha(P((p) => { p.moveTo(dx + s * 0.25, -2.35); p.quadraticCurveTo(dx + s * 0.55, -2.32, dx + s * 0.72, -2.08); }), pc.interno * 2.6, BRILHO); }
        pc.ctx.restore();
      }
      pc.ctx.restore();
      // tufos de pelo espetado nos dorsais
      for (const s of [-1, 1]) { tufo(pc, dx * k + s * 1.18 * k, -1.38, 0.5, 0.24, 3, PELO, s * (Math.PI / 2 + 0.35)); tufo(pc, dx * k + s * 1.05 * k, -1.0, 0.36, 0.18, 3, PELO2, s * (Math.PI / 2 + 0.5)); }
      pc.ctx.restore();
    }
    function troncoPerfil(pc) {
      const corpo = P((p) => { p.moveTo(-0.5, 0.1); p.quadraticCurveTo(-0.78, -0.9, -0.84, -1.7); p.quadraticCurveTo(-0.82, -2.46, -0.3, -2.7); p.lineTo(0.22, -2.68); p.quadraticCurveTo(0.8, -2.42, 0.9, -1.82); p.quadraticCurveTo(0.86, -1.3, 0.56, -1.1); p.quadraticCurveTo(0.56, -0.5, 0.46, 0.1); p.closePath(); });
      pc.peca(corpo, PELO, { sombra: 0.24 });
      pc.ctx.save(); pc.ctx.clip(corpo);
      for (let i = 0; i < 4; i++) listra(pc, -0.9, -2.0 + i * 0.38, 0.55, 0.15, 0.25);
      const bar = P((p) => { p.moveTo(0.3, -1.3); p.quadraticCurveTo(0.62, -1.2, 0.58, -0.6); p.quadraticCurveTo(0.54, -0.2, 0.48, 0.12); p.lineTo(0.18, 0.12); p.quadraticCurveTo(0.24, -0.6, 0.3, -1.3); p.closePath(); });
      pc.peca(bar, BARRIGA, { sombra: 0.1, contorno: false });
      for (let i = 0; i < 3; i++) { const y = -1.0 + i * 0.3; pc.linha(P((p) => { p.moveTo(0.3, y); p.quadraticCurveTo(0.45, y + 0.05, 0.56, y - 0.02); }), pc.interno * 1.1, MUSC_C); }
      const peito = P((p) => { p.moveTo(0.02, -2.66); p.quadraticCurveTo(0.84, -2.44, 0.94, -1.8); p.lineTo(0.9, -1.52); franja(p, 0.9, -1.52, 0.22, -1.24, 4, 0.14, -1, 0.3); p.quadraticCurveTo(0.12, -2.0, 0.02, -2.66); p.closePath(); });
      pc.peca(peito, CREME, { sombra: 0.12 });
      pc.linha(P((p) => { p.moveTo(-0.5, -2.3); p.quadraticCurveTo(-0.05, -1.9, -0.18, -1.3); p.moveTo(-0.7, -1.2); p.quadraticCurveTo(-0.4, -0.8, -0.3, -0.2); }), pc.interno * 1.2, MUSC);
      pc.ctx.restore();
      tufo(pc, -0.82, -1.6, 0.5, 0.24, 3, PELO2, -Math.PI / 2 - 0.4);
    }
    function tronco(pc) { if (perfil) troncoPerfil(pc); else troncoFrente(pc, tq ? 0.18 : 0, tq ? 0.9 : 1); }

    // ================= JUBA (v3: maior, em camadas, mechas longas descendo pelas costas; balança com _juba) =================
    function jubaForma(k, cx, larg, cy = -0.62) {
      return P((p) => {
        const rx = 1.0 * k * larg, ry = 0.95 * k, n = 17, ang0 = Math.PI * 0.88, ang1 = Math.PI * 2.12;
        const base = (t, r) => { const a = ang0 + (ang1 - ang0) * t; return [cx + Math.cos(a) * rx * r, cy + Math.sin(a) * ry * r]; };
        p.moveTo(...base(0, 0.95));
        for (let i = 0; i < n; i++) { const t0 = i / n, t1 = (i + 1) / n, tm = (t0 + t1) / 2, [bx, by] = base(t1, 0.84), [tx, ty] = base(tm + 0.035, 1.16 + (0.12 * ((i * 5) % 3)) / 2), [cxx, cyy] = base(tm - 0.02, 1.02); p.quadraticCurveTo(cxx, cyy, tx, ty + 0.12 * Math.abs(Math.cos(Math.PI * tm))); p.quadraticCurveTo(...base(tm + 0.02, 0.95), bx, by); }
        const yb = 0.35 * k, pts = [[1.04, yb + 0.05], [0.94, yb + 0.85], [0.78, yb + 0.12], [0.62, yb + 0.7], [0.46, yb + 0.08], [0.28, yb + 0.62], [0.12, yb + 0.12], [0, yb + 0.5]];
        const todos = [...pts, ...pts.map(([x, y]) => [-x, y]).reverse().slice(1)];
        for (let i = 0; i < todos.length; i++) { const [x, y] = todos[i]; if (i % 2) p.quadraticCurveTo(cx + x * rx + 0.05, y - 0.18, cx + x * rx, y); else p.quadraticCurveTo(cx + x * rx + 0.06, y + 0.12, cx + x * rx, y); }
        p.closePath();
      });
    }
    // mechas longas caindo pelas costas (vistas de lado)
    function mechasCostas(pc, bal) {
      const L = [[-0.25, -0.9, -1.05, 1.3, 0.32, PELO2], [-0.1, -0.7, -0.85, 1.75, 0.3, PELO], [0.05, -0.5, -0.62, 1.45, 0.26, PELO2], [0.1, -0.3, -0.45, 1.05, 0.22, PELO]];
      for (const [x0, y0, x1, y1, w, cor] of L) {
        const ex = x1 + bal * 0.4, ey = y1;
        pc.peca(P((p) => { p.moveTo(x0 + w, y0); p.quadraticCurveTo(x0 + w * 0.6, (y0 + ey) / 2, ex, ey); p.quadraticCurveTo(x0 - w * 0.9, (y0 + ey) / 2 - 0.1, x0 - w * 0.4, y0); p.closePath(); }), cor, { sombra: 0.14 });
        pc.linha(P((p) => { p.moveTo(x0, y0 + 0.1); p.quadraticCurveTo(x0 - w * 0.1, (y0 + ey) / 2, ex + 0.08, ey - 0.2); }), pc.interno, MUSC);
      }
    }
    function juba(pc, rig) {
      const bal = ((rig.pose && rig.pose._juba) || 0) * Math.PI / 180;
      const larg = frente || costas ? 1.06 : tq ? 0.9 : 0.74, cx = perfil ? -0.32 : tq ? -0.1 : 0;
      pc.ctx.save(); pc.ctx.rotate(bal * 0.35);
      if (lado) mechasCostas(pc, bal * 2);
      pc.peca(jubaForma(1.12, cx, larg), PELO2, { sombra: 0.18 });
      const frenteJ = jubaForma(0.96, cx, larg);
      pc.peca(frenteJ, PELO, { sombra: 0.12 });
      pc.ctx.save(); pc.ctx.clip(frenteJ);
      for (let i = 0; i < 11; i++) { const a = Math.PI * (0.95 + i * 0.105); pc.linha(P((p) => { const x0 = cx + Math.cos(a) * 0.45, y0 = -0.62 + Math.sin(a) * 0.45; p.moveTo(x0, y0); p.quadraticCurveTo(x0 + Math.cos(a) * 0.3 + 0.05, y0 + Math.sin(a) * 0.3, x0 + Math.cos(a) * 0.62, y0 + Math.sin(a) * 0.62 + 0.1); }), pc.interno * 1.2, MUSC); }
      for (const s of [-1, 1]) for (let i = 0; i < 3; i++) listra(pc, cx + s * (0.58 + i * 0.17), -0.05 + i * 0.12, s * 0.12, 0.5, 0);
      pc.ctx.restore();
      pc.ctx.restore();
    }
    // ================= CABEÇA =================
    const CRANIO = [[0, -1.26], [0.34, -1.26, 0.52, -1.04], [0.62, -0.94, 0.64, -0.8], [0.88, -0.76], [0.66, -0.64], [0.86, -0.52], [0.6, -0.44], [0.74, -0.3], [0.44, -0.26], [0.38, -0.08, 0.18, 0.0], [0, 0.03]];
    function olhoAmarelo(pc, x, y, s, pisca) {
      const gl = pc.ctx.createRadialGradient(x, y, 0.02, x, y, 0.28); gl.addColorStop(0, 'rgba(255,215,80,0.55)'); gl.addColorStop(1, 'rgba(255,180,40,0)');
      pc.preencher(P((p) => p.arc(x, y, 0.28, 0, Math.PI * 2)), gl);
      pc.preencher(P((p) => { p.moveTo(x - s * 0.16, y + 0.05); p.quadraticCurveTo(x, y - 0.12, x + s * 0.18, y - 0.1); p.quadraticCurveTo(x + s * 0.04, y + 0.1, x - s * 0.16, y + 0.05); p.closePath(); }), '#2A0C05');
      if (pisca) { pc.linha(P((p) => { p.moveTo(x - s * 0.13, y + 0.03); p.lineTo(x + s * 0.15, y - 0.06); }), pc.interno * 2.2, LISTRA); return; }
      const olho = P((p) => { p.moveTo(x - s * 0.13, y + 0.035); p.quadraticCurveTo(x, y - 0.085, x + s * 0.15, y - 0.075); p.quadraticCurveTo(x + s * 0.03, y + 0.075, x - s * 0.13, y + 0.035); p.closePath(); });
      const gi = pc.ctx.createRadialGradient(x, y - 0.01, 0.005, x, y - 0.01, 0.11); gi.addColorStop(0, '#FFF4A8'); gi.addColorStop(0.55, '#FFC92E'); gi.addColorStop(1, '#D9860F');
      pc.peca(olho, { base: gi, sombra: '#C27A10' }, { sombra: 0, espessura: pc.interno * 1.2 });
      pc.preencher(P((p) => p.ellipse(x + s * 0.01, y - 0.01, 0.013, 0.05, 0, 0, Math.PI * 2)), '#120804');
      pc.preencher(P((p) => p.arc(x - s * 0.035, y - 0.03, 0.014, 0, Math.PI * 2)), 'rgba(255,255,255,0.9)');
    }
    function cabecaFrente(pc, rig) {
      const ab = abertura(rig), ex = rig.expressao || {}, pisca = (ex.palpebra || 0) > 0.6;
      // orelhas
      for (const s of [-1, 1]) {
        pc.peca(P((p) => { p.moveTo(s * 0.16, -1.08); p.quadraticCurveTo(s * 0.3, -1.6, s * 0.56, -1.92); p.quadraticCurveTo(s * 0.72, -1.4, s * 0.62, -0.94); p.closePath(); }), PELO, { sombra: 0.16 });
        if (costas) continue;
        pc.preencher(P((p) => { p.moveTo(s * 0.26, -1.08); p.quadraticCurveTo(s * 0.38, -1.5, s * 0.55, -1.76); p.quadraticCurveTo(s * 0.62, -1.36, s * 0.55, -1.0); p.closePath(); }), '#3A1209');
        tufo(pc, s * 0.42, -1.02, 0.3, 0.42, 4, CREME, s * 0.3, 0.04);
        pc.preencher(P((p) => { p.moveTo(s * 0.5, -1.78); p.quadraticCurveTo(s * 0.56, -1.92, s * 0.56, -1.92); p.quadraticCurveTo(s * 0.62, -1.72, s * 0.64, -1.62); p.closePath(); }), LISTRA);
      }
      const cranio = simetrico(CRANIO);
      pc.peca(cranio, PELO, { sombra: 0.16 });
      if (costas) { tufo(pc, 0, -1.1, 0.7, 0.4, 5, PELO2, 0); pc.linha(P((p) => { p.moveTo(0, -1.0); p.lineTo(0, -0.3); }), pc.interno * 1.2, MUSC); return; }
      pc.ctx.save(); pc.ctx.clip(cranio);
      // marcas escuras da testa
      pc.preencher(P((p) => { p.moveTo(-0.07, -1.28); p.lineTo(0, -0.92); p.lineTo(0.07, -1.28); p.closePath(); }), LISTRA);
      for (const s of [-1, 1]) { pc.preencher(P((p) => { p.moveTo(s * 0.17, -1.26); p.quadraticCurveTo(s * 0.16, -1.08, s * 0.12, -0.98); p.quadraticCurveTo(s * 0.24, -1.1, s * 0.3, -1.24); p.closePath(); }), LISTRA); pc.preencher(P((p) => { p.moveTo(s * 0.66, -0.9); p.quadraticCurveTo(s * 0.5, -0.86, s * 0.42, -0.74); p.quadraticCurveTo(s * 0.56, -0.8, s * 0.7, -0.78); p.closePath(); }), LISTRA); }
      // bochechas claras
      pc.peca(P((p) => { p.moveTo(-0.62, -0.5); franja(p, -0.62, -0.5, -0.4, -0.12, 3, 0.1, -1); p.quadraticCurveTo(0, 0.1, 0.4, -0.12); franja(p, 0.4, -0.12, 0.62, -0.5, 3, 0.1, -1); p.quadraticCurveTo(0, -0.62, -0.62, -0.5); p.closePath(); }), CREME, { sombra: 0.08, contorno: false });
      pc.ctx.restore();
      for (const s of [-1, 1]) {
        olhoAmarelo(pc, s * 0.28, -0.8, s, pisca);
        // sobrancelha pesada (brava, desce para o meio)
        const x = s * 0.28, y = -0.8;
        pc.peca(P((p) => { p.moveTo(x - s * 0.2, y - 0.02); p.quadraticCurveTo(x, y - 0.17, x + s * 0.22, y - 0.18); p.lineTo(x + s * 0.2, y - 0.12); p.quadraticCurveTo(x, y - 0.1, x - s * 0.2, y - 0.02); p.closePath(); }), tom(LISTRA, '#200804'), { sombra: 0, contorno: false });
      }
      // ponte do focinho (vem para a frente) com brilho
      pc.peca(P((p) => { p.moveTo(-0.14, -0.86); p.quadraticCurveTo(0, -0.9, 0.14, -0.86); p.quadraticCurveTo(0.24, -0.6, 0.27, -0.4); p.lineTo(-0.27, -0.4); p.quadraticCurveTo(-0.24, -0.6, -0.14, -0.86); p.closePath(); }), PELO2, { sombra: 0.1, contorno: false });
      pc.linha(P((p) => { p.moveTo(0, -0.8); p.quadraticCurveTo(0.02, -0.6, 0, -0.46); }), pc.interno * 2.6, 'rgba(255,190,140,0.45)');
      for (const s of [-1, 1]) pc.linha(P((p) => { p.moveTo(s * 0.12, -0.82); p.quadraticCurveTo(s * 0.2, -0.62, s * 0.24, -0.42); }), pc.interno, MUSC);
      // focinho claro de baixo + boca
      const bo = 0.04 + 0.2 * ab;
      pc.peca(P((p) => { p.moveTo(-0.37, -0.44); p.quadraticCurveTo(-0.44, -0.16, -0.22, -0.05 + bo * 0.4); p.quadraticCurveTo(0, 0.05 + bo, 0.22, -0.05 + bo * 0.4); p.quadraticCurveTo(0.44, -0.16, 0.37, -0.44); p.quadraticCurveTo(0, -0.36, -0.37, -0.44); p.closePath(); }), CREME, { sombra: 0.1 });
      pc.peca(P((p) => { p.moveTo(-0.24, -0.22); p.quadraticCurveTo(0, -0.27, 0.24, -0.22); p.quadraticCurveTo(0.2, -0.18 + bo, 0, -0.14 + bo * 1.1); p.quadraticCurveTo(-0.2, -0.18 + bo, -0.24, -0.22); p.closePath(); }), tom('#4A0A12', '#2A050A'), { sombra: 0, espessura: pc.interno * 1.4 });
      pc.preencher(P((p) => p.ellipse(0, -0.16 + bo * 0.95, 0.11, 0.03 + bo * 0.14, 0, 0, Math.PI * 2)), '#C24A5A');
      for (const s of [-1, 1]) {
        // presas grandes + dentinhos
        pc.peca(P((p) => { p.moveTo(s * 0.13, -0.235); p.lineTo(s * 0.2, -0.225); p.quadraticCurveTo(s * 0.17, -0.12, s * 0.15, -0.09); p.closePath(); }), DENTE, { sombra: 0, espessura: pc.interno * 0.7 });
        pc.peca(P((p) => { const yb = -0.15 + bo * 1.05; p.moveTo(s * 0.11, yb); p.lineTo(s * 0.17, yb - 0.01); p.lineTo(s * 0.13, yb - 0.1); p.closePath(); }), DENTE, { sombra: 0, espessura: pc.interno * 0.7 });
        for (const x of [0.03, 0.08]) pc.peca(P((p) => { p.moveTo(s * (x - 0.02), -0.25); p.lineTo(s * (x + 0.02), -0.25); p.lineTo(s * x, -0.21); p.closePath(); }), DENTE, { sombra: 0, espessura: pc.interno * 0.5 });
      }
      // nariz
      pc.peca(P((p) => { p.moveTo(-0.15, -0.46); p.quadraticCurveTo(0, -0.52, 0.15, -0.46); p.quadraticCurveTo(0.14, -0.33, 0, -0.3); p.quadraticCurveTo(-0.14, -0.33, -0.15, -0.46); p.closePath(); }), NARIZ, { sombra: 0 });
      pc.preencher(P((p) => p.ellipse(-0.04, -0.45, 0.045, 0.016, -0.2, 0, Math.PI * 2)), 'rgba(255,255,255,0.6)');
      for (const s of [-1, 1]) pc.preencher(P((p) => p.ellipse(s * 0.06, -0.36, 0.025, 0.014, s * 0.4, 0, Math.PI * 2)), '#000');
      pc.linha(P((p) => { p.moveTo(0, -0.3); p.lineTo(0, -0.25); }), pc.interno, '#1A0A06');
      // topete ruivo do Téo entre as orelhas
      tufo(pc, 0, -1.18, 0.56, 0.4, 5, PELO2, 0, 0.08);
    }
    function cabecaLado(pc, rig) {
      const ab = abertura(rig), ex = rig.expressao || {}, pisca = (ex.palpebra || 0) > 0.6, k = tq ? 0.88 : 1;
      pc.peca(P((p) => { p.moveTo(-0.36, -0.9); p.quadraticCurveTo(-0.34, -1.5, -0.2, -1.86); p.quadraticCurveTo(0.02, -1.32, 0.06, -0.9); p.closePath(); }), PELO, { sombra: 0.14 });
      pc.preencher(P((p) => { p.moveTo(-0.27, -0.94); p.quadraticCurveTo(-0.27, -1.4, -0.2, -1.68); p.quadraticCurveTo(-0.06, -1.3, -0.03, -0.94); p.closePath(); }), '#3A1209');
      tufo(pc, -0.15, -0.95, 0.24, 0.32, 3, CREME, 0.1, 0.04);
      if (tq) pc.peca(P((p) => { p.moveTo(0.06, -0.96); p.quadraticCurveTo(0.14, -1.48, 0.3, -1.76); p.quadraticCurveTo(0.38, -1.25, 0.34, -0.88); p.closePath(); }), PELO2, { sombra: 0.14 });
      const bo = 0.03 + 0.16 * ab;
      // mandíbula de baixo e boca
      pc.peca(P((p) => { p.moveTo(0.05, -0.3); p.lineTo(0.78 * k, -0.34 + bo); p.quadraticCurveTo(0.8 * k, -0.24 + bo, 0.7 * k, -0.22 + bo); p.quadraticCurveTo(0.4, -0.06 + bo * 0.6, 0.0, -0.06); p.closePath(); }), CREME, { sombra: 0.08 });
      pc.preencher(P((p) => { p.moveTo(0.12, -0.35); p.lineTo(0.8 * k, -0.4); p.lineTo(0.76 * k, -0.33 + bo); p.lineTo(0.12, -0.26); p.closePath(); }), '#4A0A12');
      pc.preencher(P((p) => p.ellipse(0.42 * k, -0.3 + bo * 0.6, 0.2, 0.03 + bo * 0.15, -0.05, 0, Math.PI * 2)), '#C24A5A');
      // crânio + focinho comprido
      const cab = P((p) => { p.moveTo(-0.52, -0.4); p.quadraticCurveTo(-0.6, -0.92, -0.24, -1.06); p.quadraticCurveTo(0.12, -1.12, 0.34, -0.84); p.quadraticCurveTo(0.62 * k, -0.66, 0.92 * k, -0.56); p.quadraticCurveTo(1.0 * k, -0.47, 0.92 * k, -0.4); p.lineTo(0.14, -0.35); p.quadraticCurveTo(-0.1, -0.12, -0.36, -0.1); franja(p, -0.36, -0.1, -0.52, -0.4, 3, 0.12, 1); p.closePath(); });
      pc.peca(cab, PELO, { sombra: 0.16 });
      pc.ctx.save(); pc.ctx.clip(cab);
      pc.preencher(P((p) => { p.moveTo(0.05, -0.52); p.quadraticCurveTo(0.5 * k, -0.5, 0.98 * k, -0.45); p.lineTo(0.98 * k, -0.3); p.lineTo(0.05, -0.3); p.closePath(); }), CREME.base);
      pc.peca(P((p) => { p.moveTo(-0.5, -0.45); franja(p, -0.5, -0.45, -0.1, -0.12, 4, 0.1, 1); p.quadraticCurveTo(0.1, -0.35, 0.0, -0.55); p.quadraticCurveTo(-0.3, -0.6, -0.5, -0.45); p.closePath(); }), CREME, { sombra: 0.05, contorno: false });
      for (let i = 0; i < 3; i++) pc.preencher(P((p) => { const x = -0.22 + i * 0.13; p.moveTo(x, -1.1); p.lineTo(x + 0.06, -0.82); p.lineTo(x + 0.11, -1.1); p.closePath(); }), LISTRA);
      pc.linha(P((p) => { p.moveTo(0.3, -0.82); p.quadraticCurveTo(0.6 * k, -0.64, 0.9 * k, -0.56); }), pc.interno * 2.4, 'rgba(255,190,140,0.45)');
      pc.ctx.restore();
      for (const [x, h] of [[0.66 * k, 0.12], [0.46 * k, 0.08]]) { pc.peca(P((p) => { p.moveTo(x - 0.03, -0.38); p.lineTo(x + 0.03, -0.38); p.lineTo(x, -0.38 + h); p.closePath(); }), DENTE, { sombra: 0, espessura: pc.interno * 0.6 }); pc.peca(P((p) => { const yb = -0.27 + bo; p.moveTo(x - 0.125, yb); p.lineTo(x - 0.075, yb); p.lineTo(x - 0.1, yb - h * 0.8); p.closePath(); }), DENTE, { sombra: 0, espessura: pc.interno * 0.6 }); }
      // olho, sobrancelha, nariz
      const x = 0.27, y = -0.7;
      const gl = pc.ctx.createRadialGradient(x, y, 0.02, x, y, 0.25); gl.addColorStop(0, 'rgba(255,215,80,0.55)'); gl.addColorStop(1, 'rgba(255,180,40,0)');
      pc.preencher(P((p) => p.arc(x, y, 0.25, 0, Math.PI * 2)), gl);
      if (pisca) pc.linha(P((p) => { p.moveTo(0.16, -0.7); p.lineTo(0.38, -0.72); }), pc.interno * 2, LISTRA);
      else {
        const gi = pc.ctx.createRadialGradient(x, y, 0.005, x, y, 0.1); gi.addColorStop(0, '#FFF4A8'); gi.addColorStop(0.55, '#FFC92E'); gi.addColorStop(1, '#D9860F');
        pc.peca(P((p) => { p.moveTo(0.15, -0.69); p.quadraticCurveTo(0.27, -0.79, 0.4, -0.75); p.quadraticCurveTo(0.29, -0.63, 0.15, -0.69); p.closePath(); }), { base: gi, sombra: '#C27A10' }, { sombra: 0, espessura: pc.interno * 1.2 });
        pc.preencher(P((p) => p.ellipse(0.29, -0.71, 0.012, 0.045, 0, 0, Math.PI * 2)), '#120804');
      }
      pc.peca(P((p) => { p.moveTo(0.08, -0.74); p.quadraticCurveTo(0.26, -0.88, 0.46, -0.84); p.lineTo(0.44, -0.79); p.quadraticCurveTo(0.26, -0.8, 0.1, -0.7); p.closePath(); }), tom(LISTRA, '#200804'), { sombra: 0, contorno: false });
      pc.peca(P((p) => p.ellipse(0.93 * k, -0.5, 0.08, 0.065, -0.2, 0, Math.PI * 2)), NARIZ, { sombra: 0 });
      tufo(pc, -0.12, -1.02, 0.46, 0.34, 4, PELO2, -0.3);
    }
    function cabeca(pc, rig) {
      pc.ctx.save(); pc.ctx.scale(1.1, 1.1);
      // tufos das bochechas (atrás da cara, apontando para fora e para baixo)
      if (!costas) { if (lado) { tufo(pc, -0.05, -0.42, 0.5, 0.36, 4, PELO2, -Math.PI / 2 - 0.9); tufo(pc, 0.05, -0.3, 0.4, 0.26, 3, CREME, -Math.PI / 2 - 1.1, 0.04); }
        else for (const s of [-1, 1]) { tufo(pc, s * 0.64, -0.4, 0.42, 0.34, 4, PELO2, s * (Math.PI / 2 + 0.6)); tufo(pc, s * 0.56, -0.3, 0.34, 0.24, 3, CREME, s * (Math.PI / 2 + 0.75), 0.04); } }
      if (lado) cabecaLado(pc, rig); else cabecaFrente(pc, rig);
      pc.ctx.restore();
    }
    function pescoco(pc) { pc.peca(P((p) => p.roundRect(-0.44, -0.5, 0.88, 0.74, 0.26)), PELO, { sombra: 0.12 }); }

    // ================= BRAÇOS v3 (ombro redondo enorme, bíceps, antebraço grosso com punho de pelo e bracelete) =================
    function braco(pc) {
      const forma = P((p) => { p.moveTo(0.4, -0.12); p.quadraticCurveTo(0.05, -0.52, -0.44, -0.24); p.quadraticCurveTo(-0.7, 0.12, -0.54, 0.52); p.quadraticCurveTo(-0.44, 0.9, -0.3, LB); p.lineTo(0.28, LB); p.quadraticCurveTo(0.5, 0.82, 0.42, 0.48); p.quadraticCurveTo(0.5, 0.15, 0.4, -0.12); p.closePath(); });
      pc.peca(forma, PELO, { sombra: 0.22 });
      pc.ctx.save(); pc.ctx.clip(forma);
      listra(pc, -0.66, 0.6, 0.48, 0.14, 0.2); listra(pc, -0.6, 0.86, 0.4, 0.12, 0.25);
      // deltoide e bíceps desenhados
      pc.linha(P((p) => { p.moveTo(-0.54, 0.48); p.quadraticCurveTo(-0.14, 0.6, 0.22, 0.26); p.moveTo(0.08, 0.66); p.quadraticCurveTo(0.26, 0.86, 0.14, 1.1); }), pc.interno * 1.2, MUSC);
      pc.linha(P((p) => { p.moveTo(-0.3, -0.22); p.quadraticCurveTo(-0.5, 0.04, -0.42, 0.3); p.moveTo(0.22, 0.6); p.quadraticCurveTo(0.36, 0.76, 0.32, 0.96); }), pc.interno * 2.8, 'rgba(255,190,140,0.42)');
      pc.ctx.restore();
      tufo(pc, -0.6, 0.18, 0.5, 0.26, 3, PELO2, -Math.PI / 2 - 0.3); tufo(pc, -0.48, 0.7, 0.36, 0.2, 3, PELO, -Math.PI / 2 - 0.45);
    }
    function antebraco(pc) {
      const forma = P((p) => { p.moveTo(-0.36, -0.06); p.quadraticCurveTo(-0.56, 0.3, -0.36, 0.78); p.quadraticCurveTo(-0.28, 0.98, -0.22, LA); p.lineTo(0.21, LA); p.quadraticCurveTo(0.38, 0.48, 0.33, -0.06); p.quadraticCurveTo(0, -0.16, -0.36, -0.06); p.closePath(); });
      pc.peca(forma, PELO, { sombra: 0.22 });
      pc.ctx.save(); pc.ctx.clip(forma);
      listra(pc, -0.54, 0.4, 0.52, 0.13, 0.25); listra(pc, -0.46, 0.66, 0.44, 0.12, 0.3);
      pc.linha(P((p) => { p.moveTo(-0.1, 0.05); p.quadraticCurveTo(0.06, 0.4, -0.02, 0.78); }), pc.interno * 1.2, MUSC);
      pc.ctx.restore();
      // punho de pelo espetado no cotovelo, varrendo para trás
      pc.peca(P((p) => { p.moveTo(-0.38, -0.04); franja(p, -0.38, -0.04, -0.36, 0.7, 5, 0.24, 1, 1.0); p.quadraticCurveTo(-0.46, 0.34, -0.38, -0.04); p.closePath(); }), PELO2, { sombra: 0.1 });
      // bracelete de couro com tachas douradas no pulso
      pc.peca(P((p) => { p.moveTo(-0.26, LA - 0.36); p.quadraticCurveTo(0, LA - 0.32, 0.25, LA - 0.36); p.lineTo(0.23, LA - 0.08); p.quadraticCurveTo(0, LA - 0.04, -0.24, LA - 0.08); p.closePath(); }), COURO, { sombra: 0.1 });
      for (const x of [-0.14, 0.0, 0.14]) pc.peca(P((p) => p.arc(x, LA - 0.21, 0.035, 0, Math.PI * 2)), METAL, { sombra: 0, espessura: pc.interno * 0.6 });
      tufo(pc, 0.0, LA - 0.02, 0.5, 0.15, 5, PELO2, Math.PI);
    }
    function mao(pc, rig) { pc.ctx.save(); pc.ctx.scale(1.32, 1.32); maoBase(pc, rig); pc.ctx.restore(); }
    function maoBase(pc, rig) {
      const curl = ((rig.pose && rig.pose._maos) || {}).fechada ? 0.5 : 0.18;
      pc.peca(P((p) => { p.moveTo(-0.23, -0.04); p.lineTo(0.22, -0.04); p.quadraticCurveTo(0.31, 0.18, 0.27, 0.38); p.lineTo(-0.27, 0.38); p.quadraticCurveTo(-0.32, 0.15, -0.23, -0.04); p.closePath(); }), PELO, { sombra: 0.12 });
      for (let i = 0; i < 4; i++) {
        const x = -0.2 + i * 0.13, L1 = 0.27 - Math.abs(i - 1.5) * 0.03, c = curl;
        pc.peca(P((p) => { p.moveTo(x - 0.065, 0.32); p.quadraticCurveTo(x - 0.075, 0.32 + L1 * 0.6, x - 0.04 + c * 0.05, 0.32 + L1); p.lineTo(x + 0.05 + c * 0.05, 0.32 + L1 - 0.01); p.quadraticCurveTo(x + 0.07, 0.32 + L1 * 0.5, x + 0.065, 0.32); p.closePath(); }), i % 2 ? PELO : PELO2, { sombra: 0.1 });
        // garra preta curva
        const gx = x + 0.005 + c * 0.05, gy = 0.3 + L1;
        pc.peca(P((p) => { p.moveTo(gx - 0.042, gy - 0.02); p.quadraticCurveTo(gx + 0.02 + c * 0.1, gy + 0.04, gx - 0.005 + c * 0.12, gy + 0.26); p.quadraticCurveTo(gx + 0.04, gy + 0.06, gx + 0.045, gy - 0.02); p.closePath(); }), GARRA, { sombra: 0.05, espessura: pc.interno * 0.7 });
        pc.linha(P((p) => { p.moveTo(gx - 0.012, gy); p.quadraticCurveTo(gx + 0.01, gy + 0.08, gx + c * 0.1, gy + 0.2); }), pc.interno * 0.9, 'rgba(255,255,255,0.45)');
      }
      // polegar (lado de dentro)
      pc.peca(P((p) => { p.moveTo(0.22, 0.05); p.quadraticCurveTo(0.38, 0.12, 0.36, 0.3); p.lineTo(0.27, 0.3); p.quadraticCurveTo(0.26, 0.18, 0.18, 0.14); p.closePath(); }), PELO, { sombra: 0.1 });
      pc.peca(P((p) => { p.moveTo(0.27, 0.29); p.lineTo(0.36, 0.29); p.quadraticCurveTo(0.36, 0.38, 0.3, 0.46); p.quadraticCurveTo(0.3, 0.36, 0.27, 0.29); p.closePath(); }), GARRA, { sombra: 0, espessura: pc.interno * 0.6 });
      tufo(pc, -0.02, 0.0, 0.5, 0.14, 5, PELO, Math.PI);
    }

    // ================= QUADRIL, JAQUETA AMARRADA, PERNAS DE LOBO (coxa, canela, metatarso + pata sempre reta no chão) =================
    function quadril(pc) {
      const k = perfil ? 0.7 : tq ? 0.9 : 1, c = tq ? 0.12 : perfil ? 0.12 : 0;
      pc.peca(P((p) => { p.moveTo(c - 0.7 * k, -0.08); p.lineTo(c + 0.7 * k, -0.08); p.quadraticCurveTo(c + 0.88 * k, 0.3, c + 0.82 * k, 0.6); p.lineTo(c - 0.82 * k, 0.6); p.quadraticCurveTo(c - 0.88 * k, 0.3, c - 0.7 * k, -0.08); p.closePath(); }), CALCA, { sombra: 0.14 });
    }
    function cinto(pc) {
      const k = perfil ? 0.7 : tq ? 0.9 : 1, c = tq ? 0.12 : perfil ? 0.12 : 0;
      pc.peca(P((p) => { p.moveTo(c - 0.74 * k, -0.12); p.quadraticCurveTo(c, -0.05, c + 0.74 * k, -0.12); p.lineTo(c + 0.75 * k, 0.1); p.quadraticCurveTo(c, 0.17, c - 0.75 * k, 0.1); p.closePath(); }), COURO, { sombra: 0.08 });
      if (!costas) { const fx = c + (perfil ? 0.25 : 0); pc.peca(P((p) => p.roundRect(fx - 0.13, -0.12, 0.26, 0.26, 0.04)), METAL, { sombra: 0.05 }); pc.preencher(P((p) => p.roundRect(fx - 0.06, -0.05, 0.12, 0.12, 0.02)), COURO.base); }
      if (frente || tq) {
        const kx = c + 0.2 * k;
        for (const [s, comp] of [[-1, 1.0], [1, 0.84]]) pc.peca(P((p) => { p.moveTo(kx - 0.05, 0.12); p.quadraticCurveTo(kx + s * 0.24, 0.42, kx + s * 0.18, comp); franja(p, kx + s * 0.18, comp, kx + s * 0.4, comp - 0.1, 3, 0.11, s); p.quadraticCurveTo(kx + s * 0.34, 0.42, kx + 0.08, 0.1); p.closePath(); }), VERDE, { sombra: 0.12 });
        pc.peca(P((p) => p.ellipse(kx, 0.12, 0.15, 0.12, 0.3, 0, Math.PI * 2)), VERDE, { sombra: 0.1 });
        pc.linha(P((p) => { p.moveTo(kx - 0.1, 0.08); p.quadraticCurveTo(kx, 0.16, kx + 0.1, 0.1); }), pc.interno, 'rgba(20,50,30,0.7)');
      }
    }
    function jaqueta(pc, rig) {
      const bal = ((rig.pose && rig.pose._cauda) || 0) * 0.004;
      const k = perfil ? 0.62 : tq ? 0.9 : 1, c = perfil ? -0.22 : tq ? 0.05 : 0, L = 1.3;
      pc.peca(P((p) => { p.moveTo(c - 0.8 * k, 0.0); p.quadraticCurveTo(c, -0.1, c + 0.8 * k, 0.0); p.quadraticCurveTo(c + 1.06 * k, 0.7, c + 1.1 * k + bal, L); franja(p, c + 1.1 * k + bal, L, c - 1.1 * k + bal, L - 0.1, 9, 0.22, -1, 0); p.quadraticCurveTo(c - 1.06 * k, 0.7, c - 0.8 * k, 0.0); p.closePath(); }), VERDE, { sombra: 0.22 });
      pc.linha(P((p) => { p.moveTo(c - 0.6 * k, 0.2); p.quadraticCurveTo(c - 0.75 * k, 0.7, c - 0.82 * k, 1.1); p.moveTo(c + 0.56 * k, 0.24); p.quadraticCurveTo(c + 0.7 * k, 0.7, c + 0.86 * k, 1.12); }), pc.interno * 1.1, 'rgba(20,50,30,0.6)');
    }
    const C = (escuro) => (escuro ? CALCA2 : CALCA), PL = (escuro) => (escuro ? PELO2 : PELO);
    // coxa: músculo grosso de pelo + perna da bermuda rasgada por cima
    const coxa = (escuro) => (pc) => {
      pc.peca(P((p) => { p.moveTo(-0.46, -0.1); p.lineTo(0.46, -0.1); p.quadraticCurveTo(0.66, 0.5, 0.36, LC + 0.04); p.lineTo(-0.32, LC + 0.04); p.quadraticCurveTo(-0.62, 0.6, -0.46, -0.1); p.closePath(); }), PL(escuro), { sombra: 0.2 });
      pc.linha(P((p) => { p.moveTo(0.1, 0.95); p.quadraticCurveTo(0.3, 1.1, 0.22, LC); }), pc.interno, MUSC);
      pc.peca(P((p) => { p.moveTo(-0.52, -0.14); p.lineTo(0.52, -0.14); p.quadraticCurveTo(0.7, 0.4, 0.56, 0.82); franja(p, 0.56, 0.82, -0.54, 0.86, 7, 0.16, 1, 0); p.quadraticCurveTo(-0.7, 0.4, -0.52, -0.14); p.closePath(); }), C(escuro), { sombra: 0.16 });
      pc.linha(P((p) => { p.moveTo(-0.32, 0.3); p.quadraticCurveTo(-0.06, 0.42, 0.12, 0.36); p.moveTo(0.05, 0.62); p.quadraticCurveTo(0.25, 0.7, 0.42, 0.64); }), pc.interno * 1.2, 'rgba(70,52,30,0.6)');
      const r = P((p) => { p.moveTo(-0.18, 0.48); p.lineTo(-0.02, 0.4); p.lineTo(0.12, 0.52); p.lineTo(0.0, 0.62); p.closePath(); });
      pc.preencher(r, PL(escuro).base); pc.linha(r, pc.interno, 'rgba(70,40,20,0.75)');
      tufo(pc, 0, LC * 0.72, 0.56, 0.16, 5, PL(escuro), Math.PI);
    };
    // canela: panturrilha alta atrás, afina até o calcanhar (que fica no alto, como no lobo)
    const canela = (escuro) => (pc) => {
      pc.peca(P((p) => { p.moveTo(-0.36, -0.04); p.quadraticCurveTo(-0.58, 0.32, -0.4, 0.7); p.quadraticCurveTo(-0.3, 1.0, -0.2, LK + 0.03); p.lineTo(0.2, LK + 0.03); p.quadraticCurveTo(0.34, 0.6, 0.34, -0.04); p.closePath(); }), PL(escuro), { sombra: 0.2 });
      pc.linha(P((p) => { p.moveTo(-0.32, 0.62); p.quadraticCurveTo(-0.12, 0.6, -0.02, 0.86); }), pc.interno * 1.1, MUSC);
      listra(pc, -0.4, 0.3, 0.36, 0.11, 0.3);
      // pelo espetado atrás da panturrilha
      pc.peca(P((p) => { p.moveTo(-0.36, 0.1); franja(p, -0.36, 0.1, -0.24, 0.9, 4, 0.18, 1, 0.9); p.quadraticCurveTo(-0.44, 0.5, -0.36, 0.1); p.closePath(); }), PELO2, { sombra: 0.08 });
    };
    // metatarso (comprido e fino) + pata: a pata gira ao contrário para ficar sempre reta no chão
    function nivelar(pc) { const m = pc.ctx.getTransform(), det = m.a * m.d - m.b * m.c; if (det > 0) pc.ctx.rotate(-Math.atan2(m.b, m.a)); else pc.ctx.rotate(Math.atan2(-m.b, -m.a)); }
    const pe = (escuro) => (pc) => {
      const cor = PL(escuro);
      pc.peca(P((p) => { p.moveTo(-0.22, -0.04); p.lineTo(0.22, -0.04); p.quadraticCurveTo(0.26, LM * 0.6, 0.2, LM + 0.04); p.lineTo(-0.2, LM + 0.04); p.quadraticCurveTo(-0.27, LM * 0.6, -0.22, -0.04); p.closePath(); }), cor, { sombra: 0.16 });
      // faixa de couro com fivela no calcanhar
      pc.peca(P((p) => { p.moveTo(-0.26, 0.08); p.quadraticCurveTo(0, 0.13, 0.26, 0.08); p.lineTo(0.26, 0.3); p.quadraticCurveTo(0, 0.35, -0.26, 0.3); p.closePath(); }), COURO, { sombra: 0.08 });
      pc.peca(P((p) => p.roundRect(-0.05, 0.12, 0.1, 0.13, 0.02)), METAL, { sombra: 0 });
      tufo(pc, -0.15, 0.0, 0.3, 0.2, 3, cor, -Math.PI / 2 - 0.6, 0.05);
      pc.ctx.save(); pc.ctx.translate(0, LM); nivelar(pc); pc.ctx.scale(1.25, 1.25);
      if (lado) {
        pc.peca(P((p) => { p.moveTo(-0.18, -0.08); p.quadraticCurveTo(-0.24, 0.18, -0.1, 0.24); p.lineTo(0.52, 0.24); p.quadraticCurveTo(0.66, 0.2, 0.62, 0.08); p.quadraticCurveTo(0.46, -0.06, 0.1, -0.1); p.closePath(); }), cor, { sombra: 0.14 });
        pc.linha(P((p) => { for (const x of [0.28, 0.42]) { p.moveTo(x, 0.04); p.quadraticCurveTo(x + 0.04, 0.14, x + 0.02, 0.22); } }), pc.interno, MUSC);
        for (const x of [0.4, 0.52, 0.62]) pc.peca(P((p) => { p.moveTo(x - 0.03, 0.12); p.quadraticCurveTo(x + 0.13, 0.14, x + 0.16, 0.3); p.quadraticCurveTo(x + 0.05, 0.22, x - 0.03, 0.2); p.closePath(); }), GARRA, { sombra: 0, espessura: pc.interno * 0.6 });
      } else {
        pc.peca(P((p) => { p.moveTo(-0.24, -0.06); p.lineTo(0.24, -0.06); p.quadraticCurveTo(0.36, 0.1, 0.34, 0.2); p.lineTo(-0.34, 0.2); p.quadraticCurveTo(-0.36, 0.1, -0.24, -0.06); p.closePath(); }), cor, { sombra: 0.14 });
        for (const x of [-0.27, -0.09, 0.09, 0.27]) { pc.peca(P((p) => { p.moveTo(x - 0.1, 0.12); p.quadraticCurveTo(x - 0.12, 0.26, x, 0.27); p.quadraticCurveTo(x + 0.12, 0.26, x + 0.1, 0.12); p.closePath(); }), cor, { sombra: 0.1 }); const s = Math.sign(x);
          pc.peca(P((p) => { p.moveTo(x - 0.045, 0.22); p.quadraticCurveTo(x + s * 0.02, 0.27, x + s * 0.05, 0.42); p.quadraticCurveTo(x + s * 0.06, 0.28, x + 0.045, 0.22); p.closePath(); }), GARRA, { sombra: 0, espessura: pc.interno * 0.7 }); }
      }
      pc.ctx.restore();
    };
    // rabo grande e cheio, balança com _cauda (graus)
    function cauda(pc, rig) {
      const a = ((rig.pose && rig.pose._cauda) || 0) * Math.PI / 180, rot = (b0, pts) => pts.map(([x, y]) => { const dx = x - b0[0], dy = y - b0[1]; return [b0[0] + dx * Math.cos(a) - dy * Math.sin(a), b0[1] + dx * Math.sin(a) + dy * Math.cos(a)]; });
      const faz = (b0, b1, b2, w) => { const [c1, c2] = rot(b0, [b1, b2]); rabo(pc, b0, c1, c2, w); };
      if (perfil) return faz([-0.3, 0.1], [-2.1, -0.1], [-1.8, 2.3], 0.5);
      if (tq) return faz([-0.2, 0.1], [-1.9, 0.2], [-1.6, 2.4], 0.48);
      if (costas) return faz([0.0, 0.15], [1.2, 0.7], [0.6, 2.6], 0.56);
      faz([0.3, 0.2], [1.95, 0.35], [1.65, 2.45], 0.46);
    }

    // ================= MONTAGEM =================
    const SHX = 1.1, qx = 0.42;
    const fZ = { cauda: 0.2, jaqueta: 0.5, coxa_e: 1, canela_e: 1.05, pe_e: 1.1, coxa_d: 1, canela_d: 1.05, pe_d: 1.1, quadril: 0.9, pescoco: 2.6, tronco: 3, juba: 2.9, braco_e: 5, antebraco_e: 5.1, mao_e: 5.2, braco_d: 5, antebraco_d: 5.1, mao_d: 5.2, cabeca: 6 };
    const lZ = { braco_e: 0.4, antebraco_e: 0.45, mao_e: 0.5, coxa_e: 0.7, canela_e: 0.75, pe_e: 0.8, cauda: 0.3, jaqueta: 0.6, quadril: 1.5, coxa_d: 2, canela_d: 2.05, pe_d: 2.1, pescoco: 2.6, tronco: 3, juba: 2.8, braco_d: 5, antebraco_d: 5.1, mao_d: 5.2, cabeca: 6 };
    const z = lado ? { ...lZ } : { ...fZ };
    if (costas) { z.cauda = 4; z.jaqueta = 3.9; z.cabeca = 3.6; z.juba = 3.5; }
    const eL = lado, esp = lado ? 1 : -1;
    const bx = perfil ? [0.1, -0.14] : tq ? [-SHX * 0.85, SHX * 0.7] : [-SHX, SHX];
    const lx = perfil ? [0.08, -0.1] : tq ? [-qx * 0.8, qx * 0.9] : [-qx, qx];
    const partes = [
      { nome: 'quadril', pai: null, pivo: [0, HIP], z: z.quadril, desenhar: quadril },
      { nome: 'cinto', pai: 'quadril', pivo: [0, 0], z: 1.6, desenhar: cinto },
      { nome: 'jaqueta', pai: 'quadril', pivo: [0, 0.02], z: z.jaqueta, desenhar: jaqueta },
      { nome: 'cauda', pai: 'quadril', pivo: [0, 0.05], z: z.cauda, desenhar: cauda },
      { nome: 'coxa_d', pai: 'quadril', pivo: [lx[0], 0.25], z: z.coxa_d, grupo: 'perna_d', desenhar: coxa(false) },
      { nome: 'canela_d', pai: 'coxa_d', pivo: [0, LC], z: z.canela_d, grupo: 'perna_d', desenhar: canela(false) },
      { nome: 'pe_d', pai: 'canela_d', pivo: [0, LK], z: z.pe_d, desenhar: pe(false) },
      { nome: 'coxa_e', pai: 'quadril', pivo: [lx[1], 0.25], z: z.coxa_e, grupo: 'perna_e', espelho: esp, desenhar: coxa(eL) },
      { nome: 'canela_e', pai: 'coxa_e', pivo: [0, LC], z: z.canela_e, grupo: 'perna_e', espelho: esp, desenhar: canela(eL) },
      { nome: 'pe_e', pai: 'canela_e', pivo: [0, LK], z: z.pe_e, espelho: esp, desenhar: pe(eL) },
      { nome: 'tronco', pai: 'quadril', pivo: [0, -0.05], z: z.tronco, desenhar: tronco },
      { nome: 'juba', pai: 'tronco', pivo: [lado ? 0.05 : 0, -2.42], z: z.juba, desenhar: juba },
      { nome: 'pescoco', pai: 'tronco', pivo: [lado ? 0.14 : 0, -2.42], z: z.pescoco, desenhar: pescoco },
      { nome: 'cabeca', pai: 'pescoco', pivo: [lado ? 0.1 : 0, -0.2], z: z.cabeca, desenhar: cabeca },
      { nome: 'braco_d', pai: 'tronco', pivo: [bx[0], -2.04], z: z.braco_d, grupo: 'braco_d', desenhar: braco },
      { nome: 'antebraco_d', pai: 'braco_d', pivo: [0, LB], z: z.antebraco_d, grupo: 'braco_d', desenhar: antebraco },
      { nome: 'mao_d', pai: 'antebraco_d', pivo: [0, LA], z: z.mao_d, desenhar: mao },
      { nome: 'braco_e', pai: 'tronco', pivo: [bx[1], -2.04], z: z.braco_e, grupo: 'braco_e', espelho: esp, desenhar: braco },
      { nome: 'antebraco_e', pai: 'braco_e', pivo: [0, LB], z: z.antebraco_e, grupo: 'braco_e', espelho: esp, desenhar: antebraco },
      { nome: 'mao_e', pai: 'antebraco_e', pivo: [0, LA], z: z.mao_e, espelho: esp, desenhar: mao },
    ];
    if (costas) for (const p of partes) { const d = /_d$/.test(p.nome), e = /_e$/.test(p.nome); if (!d && !e) continue; p.espelho = d ? -1 : 1; if (p.pai === 'tronco' || p.pai === 'quadril') p.pivo = [-p.pivo[0], p.pivo[1]]; }
    return {
      nome: 'Téo lobisomem', vista, opcoes, alturaEmH: A, larguraOmbrosH: lado ? 1.7 : 2.8, fatorContorno: 1.5,
      partes, poses: Object.fromEntries(Object.entries(window.TEO_LOBISOMEM_POSES).map(([k, v]) => [k, v.angulos])), expressoes: window.TEO_LOBISOMEM_EXPR,
    };
  };

  // ================= MOVIMENTOS E ATAQUES DA FERA =================
  // Cada função devolve { vista, pose (ângulos), expressao, dx, dy (deslocamento em H, +x = para frente), fx }.
  // fx.rastro = ['d'] / ['d','e'] → desenhar o rastro das garras dessa mão; fx.onda / fx.rugido / fx.poeira / fx.vel / fx.impacto = 0..1.
  // tremor = intensidade do tremor de câmera (0..1).
  (function () {
    const POS = () => window.TEO_LOBISOMEM_POSES;
    const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), suave = (k) => k * k * (3 - 2 * k), rapido = (k) => 1 - Math.pow(1 - k, 3);
    const misturar = (a, b, k) => { const o = {}; for (const ch of new Set([...Object.keys(a), ...Object.keys(b)])) { const va = a[ch], vb = b[ch]; if (Array.isArray(va) || Array.isArray(vb)) { const z0 = /^_escala/.test(ch) ? [1, 1] : [0, 0], x = va || z0, y = vb || z0; o[ch] = [x[0] + (y[0] - x[0]) * k, x[1] + (y[1] - x[1]) * k]; } else o[ch] = (va || 0) + ((vb || 0) - (va || 0)) * k; } return o; };
    // chaves: [[k, pose, 'golpe'?], ...] — 'golpe' chega rápido (como um soco) em vez de suave
    const chaves = (lista, k) => { if (k <= lista[0][0]) return { ...lista[0][1] }; for (let i = 0; i < lista.length - 1; i++) { const [k0, p0] = lista[i], [k1, p1, tipo] = lista[i + 1]; if (k <= k1) { const u = (k - k0) / (k1 - k0); return misturar(p0, p1, tipo === 'golpe' ? rapido(u) : suave(u)); } } return { ...lista[lista.length - 1][1] }; };
    const num = (lista, k) => { if (k <= lista[0][0]) return lista[0][1]; for (let i = 0; i < lista.length - 1; i++) { const [k0, v0] = lista[i], [k1, v1, tipo] = lista[i + 1]; if (k <= k1) { const u = (k - k0) / (k1 - k0); return v0 + (v1 - v0) * (tipo === 'golpe' ? rapido(u) : suave(u)); } } return lista[lista.length - 1][1]; };
    const vivo = (pose, t, f = 1) => ({ ...pose, _cauda: (pose._cauda || 0) + 10 * f * Math.sin(t * 1.7), _juba: (pose._juba || 0) + 5 * f * Math.sin(t * 1.7 + 1.1) });
    const M = {
      respira(t, vista = 'frente') {
        const nome = vista === 'frente' ? 'parado' : vista, b = POS()[nome].angulos, s = Math.sin(t * 2.3), s2 = Math.sin(t * 2.3 + 0.7);
        const pose = { ...b, braco_d: (b.braco_d || 0) + 3 * s, braco_e: (b.braco_e || 0) - 3 * s, antebraco_d: (b.antebraco_d || 0) - 2 * s2, antebraco_e: (b.antebraco_e || 0) + 2 * s2, cabeca: (b.cabeca || 0) + 2 * s2, _escala_tronco: [1 + 0.012 * s, 1 + 0.02 * s], _desloca: [(b._desloca || [0, 0])[0], (b._desloca || [0, 0])[1] + 0.025 * s] };
        return { vista, pose: vivo(pose, t), expressao: 'raiva', dx: 0, dy: 0 };
      },
      anda(t) {
        const f = 1.15, ph = 2 * Math.PI * f * t, b = POS().perfil.angulos, perna = (p) => { const s = Math.sin(ph + p), c = Math.cos(ph + p); return [-12 - 26 * s, 38 + 32 * Math.max(0, c), -34 - 12 * s]; };
        const [cd, kd, pd] = perna(0), [ce, ke, pe] = perna(Math.PI);
        const pose = { ...b, coxa_d: cd, canela_d: kd, pe_d: pd, coxa_e: ce, canela_e: ke, pe_e: pe, braco_d: -14 + 22 * Math.sin(ph + Math.PI), antebraco_d: -44, braco_e: -6 + 22 * Math.sin(ph), antebraco_e: -40, tronco: 14 + 2 * Math.sin(2 * ph), cabeca: -14 - 2 * Math.sin(2 * ph), _desloca: [0, 0.3 - 0.06 * Math.abs(Math.sin(ph))], _cauda: 9 * Math.sin(ph), _juba: 6 * Math.sin(2 * ph) };
        return { vista: 'perfil', pose, expressao: 'raiva', dx: 1.7 * t, dy: 0, vel: 1.7 };
      },
      corre(t) {
        const f = 2.1, ph = 2 * Math.PI * f * t, b = POS().perfil.angulos, perna = (p) => { const s = Math.sin(ph + p), c = Math.cos(ph + p); return [-18 - 46 * s, 34 + 62 * Math.max(0, c), -40 - 26 * s]; };
        const [cd, kd, pd] = perna(0), [ce, ke, pe] = perna(Math.PI);
        const pose = { ...b, coxa_d: cd, canela_d: kd, pe_d: pd, coxa_e: ce, canela_e: ke, pe_e: pe, braco_d: -34 + 56 * Math.sin(ph + Math.PI), antebraco_d: -62 + 18 * Math.sin(ph), braco_e: -26 + 56 * Math.sin(ph), antebraco_e: -58 - 18 * Math.sin(ph), tronco: 32 + 4 * Math.sin(2 * ph), cabeca: -30 - 3 * Math.sin(2 * ph), _garras: 1, _desloca: [0, 0.42 - 0.3 * Math.abs(Math.sin(ph))], _cauda: 16 + 10 * Math.sin(ph), _juba: 10 * Math.sin(2 * ph) };
        return { vista: 'perfil', pose, expressao: 'rugido', dx: 4.8 * t, dy: 0, vel: 4.8, fx: { vel: 0.6 } };
      },
      // ---- ataques: k vai de 0 a 1 durante o ataque (duração sugerida em DUR) ----
      garra(k, t = 0) {
        const G = POS().garras.angulos;
        const pose = chaves([[0, G], [0.3, { ...G, braco_d: 152, antebraco_d: 14, mao_d: 6, tronco: 8, cabeca: -2, braco_e: -40, antebraco_e: 50 }], [0.44, { ...G, braco_d: -40, antebraco_d: -18, mao_d: 8, tronco: -12, cabeca: 10, braco_e: -24 }, 'golpe'], [0.58, { ...G, braco_d: -58, antebraco_d: -34, mao_d: 14, tronco: -15, cabeca: 12, braco_e: -20 }], [1, G]], k);
        return { vista: 'frente', pose: vivo(pose, t), expressao: k > 0.25 && k < 0.7 ? 'rugido' : 'raiva', dx: 0, dy: 0, fx: { rastro: k > 0.32 && k < 0.62 ? ['d'] : [], impacto: cl((k - 0.44) / 0.12) * (k < 0.56 ? 1 : 0) } };
      },
      garraDupla(k, t = 0) {
        const G = POS().garras.angulos;
        const pose = chaves([[0, G], [0.34, { ...G, braco_d: 158, antebraco_d: 18, mao_d: 10, braco_e: -158, antebraco_e: -18, mao_e: -10, cabeca: -10, tronco: 0, _escala_tronco: [1.04, 1.05], _desloca: [0, 0.0] }], [0.48, { ...G, braco_d: -46, antebraco_d: -14, braco_e: 46, antebraco_e: 14, cabeca: 14, _desloca: [0, 0.36] }, 'golpe'], [0.62, { ...G, braco_d: -60, antebraco_d: -26, braco_e: 60, antebraco_e: 26, cabeca: 16, _desloca: [0, 0.4] }], [1, G]], k);
        return { vista: 'frente', pose: vivo(pose, t), expressao: k > 0.2 && k < 0.75 ? 'rugido' : 'raiva', dx: 0, dy: 0, fx: { rastro: k > 0.36 && k < 0.64 ? ['d', 'e'] : [], impacto: k > 0.47 && k < 0.6 ? 1 - (k - 0.47) / 0.13 : 0 }, tremor: k > 0.47 && k < 0.62 ? 0.5 : 0 };
      },
      bote(k, t = 0) {
        const P0 = POS().perfil.angulos, B = POS().bote.angulos;
        const agacha = { ...P0, tronco: 42, cabeca: -32, coxa_d: -70, canela_d: 112, pe_d: -62, coxa_e: -42, canela_e: 104, pe_e: -72, braco_d: -46, antebraco_d: -30, braco_e: -24, antebraco_e: -30, _garras: 1, _desloca: [0, 1.05], _cauda: -10 };
        const pousa = { ...agacha, tronco: 46, cabeca: -26, braco_d: -78, antebraco_d: -16, braco_e: -64, antebraco_e: -20, _desloca: [0, 1.15], _cauda: 22 };
        const pose = chaves([[0, P0], [0.28, agacha], [0.36, { ...B, _desloca: [0, -0.2] }, 'golpe'], [0.62, B], [0.7, pousa, 'golpe'], [0.82, pousa], [1, P0]], k);
        const dy = -num([[0, 0], [0.34, 0], [0.5, 3.2], [0.69, 0]], k) * (k > 0.34 && k < 0.69 ? 1 : 0), dx = num([[0, 0], [0.32, 0], [0.69, 5.6], [1, 5.6]], k);
        return { vista: 'perfil', pose: vivo(pose, t, 0.6), expressao: k > 0.2 && k < 0.85 ? 'rugido' : 'raiva', dx, dy, fx: { poeira: k > 0.3 && k < 0.5 ? (k - 0.3) / 0.2 : k > 0.68 && k < 0.95 ? (k - 0.68) / 0.27 : 0, rastro: k > 0.62 && k < 0.8 ? ['d', 'e'] : [], vel: k > 0.36 && k < 0.66 ? 0.8 : 0, impacto: k > 0.68 && k < 0.78 ? 1 - (k - 0.68) / 0.1 : 0 }, tremor: k > 0.68 && k < 0.8 ? 0.7 : 0 };
      },
      investida(k, t = 0) {
        const P0 = POS().perfil.angulos;
        const recua = { ...P0, tronco: 4, cabeca: -6, braco_d: 30, antebraco_d: -60, braco_e: 40, antebraco_e: -50, coxa_d: -10, canela_d: 50, coxa_e: 28, canela_e: 40, _desloca: [0, 0.4] };
        const carga = { ...P0, tronco: 50, cabeca: -42, braco_d: 46, antebraco_d: -30, braco_e: 62, antebraco_e: -24, coxa_d: -56, canela_d: 50, pe_d: -30, coxa_e: 40, canela_e: 30, pe_e: -10, _garras: 1, _desloca: [0, 0.75], _cauda: 30, _juba: -14 };
        const pose = chaves([[0, P0], [0.25, recua], [0.42, carga, 'golpe'], [0.78, { ...carga, coxa_d: 10, coxa_e: -30 }], [0.86, { ...carga, tronco: 20, braco_d: -60, braco_e: -40, _desloca: [0, 0.5] }, 'golpe'], [1, P0]], k);
        const dx = num([[0, 0], [0.25, -0.5], [0.42, 0.4, 'golpe'], [0.8, 7.2], [0.9, 7.6], [1, 7.6]], k);
        return { vista: 'perfil', pose: vivo(pose, t, 0.5), expressao: k > 0.3 ? 'rugido' : 'raiva', dx, dy: 0, fx: { vel: k > 0.42 && k < 0.82 ? 1 : 0, poeira: k > 0.4 && k < 0.9 ? (k - 0.4) / 0.5 : 0, impacto: k > 0.8 && k < 0.92 ? 1 - (k - 0.8) / 0.12 : 0 }, tremor: k > 0.8 && k < 0.92 ? 0.8 : 0 };
      },
      rugido(k, t = 0) {
        const P = POS().parado.angulos, Rg = POS().rugindo.angulos;
        const inspira = { ...P, cabeca: -14, braco_d: 28, antebraco_d: -30, braco_e: -28, antebraco_e: 30, _escala_tronco: [1.05, 1.06], _desloca: [0, -0.05] };
        const tr = k > 0.42 && k < 0.86 ? Math.sin(t * 60) * 2.2 : 0;
        const ruge = { ...Rg, cabeca: 10, braco_d: 70, antebraco_d: -30, mao_d: -20, braco_e: -70, antebraco_e: 30, mao_e: 20, _escala_tronco: [1.04, 1.03], _desloca: [0, 0.24] };
        const pose = chaves([[0, P], [0.3, inspira], [0.42, ruge, 'golpe'], [0.86, { ...ruge, cabeca: 12 }], [1, P]], k);
        pose.cabeca += tr; pose.tronco = (pose.tronco || 0) + tr * 0.4; pose._juba = 14 * Math.sin(t * 25) * (k > 0.42 && k < 0.86 ? 1 : 0);
        return { vista: 'frente', pose: vivo(pose, t, 0.5), expressao: k > 0.36 && k < 0.9 ? 'rugido' : 'raiva', dx: 0, dy: 0, fx: { rugido: k > 0.42 && k < 0.95 ? (k - 0.42) / 0.53 : 0 }, tremor: k > 0.42 && k < 0.86 ? 0.45 : 0 };
      },
      pisao(k, t = 0) {
        const P = POS().parado.angulos;
        const ergue = { ...P, braco_d: 166, antebraco_d: -18, mao_d: -10, braco_e: -166, antebraco_e: 18, mao_e: 10, cabeca: -12, _garras: 1, _escala_tronco: [1.03, 1.04] };
        const bate = { ...P, braco_d: 8, antebraco_d: -6, braco_e: -8, antebraco_e: 6, cabeca: 16, tronco: 0, coxa_d: 38, canela_d: -64, pe_d: 26, coxa_e: -38, canela_e: 64, pe_e: -26, _garras: 1, _desloca: [0, 1.05] };
        const pose = chaves([[0, P], [0.32, ergue], [0.48, bate, 'golpe'], [0.74, bate], [1, P]], k);
        const dy = -num([[0, 0], [0.3, 0], [0.4, 0.7], [0.48, 0, 'golpe']], k) * (k < 0.48 ? 1 : 0);
        return { vista: 'frente', pose: vivo(pose, t, 0.5), expressao: k > 0.25 && k < 0.85 ? 'rugido' : 'raiva', dx: 0, dy, fx: { onda: k > 0.48 ? (k - 0.48) / 0.52 : 0, impacto: k > 0.47 && k < 0.58 ? 1 - (k - 0.47) / 0.11 : 0 }, tremor: k > 0.47 && k < 0.7 ? 1 : 0 };
      },
    };
    M.DUR = { garra: 1.1, garraDupla: 1.3, bote: 1.7, investida: 1.5, rugido: 1.9, pisao: 1.7 };
    window.FERA_MOV = M;
  })();

})();
