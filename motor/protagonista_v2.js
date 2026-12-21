// Protagonista (bode branco, design do autor) no modelo dos bonecos do vídeo de referência.
// Unidade: raio da cabeça = 100. Origem = chão, entre os pés. y cresce pra baixo.
// Proporção do ref: ~5 cabeças de altura, cabeça em círculo perfeito, rosto mínimo, membros-tubo, mãos detalhadas.
(function () {
  const E = window.Estilo;
  const R = 100;

  const COR = {
    pelo: '#F3EFF7',
    peloSombra: '#D6CCE3',
    cabelo: '#F8F5FB',
    cabeloSombra: '#D9CFE7',
    chifre: '#BDB2CB',
    camisa: '#2E2838',
    calca: '#2A2431',
    rebite: '#A39AB2',
    iris: '#F3C23B',
    pupila: '#2A1B2F',
    marca: '#16111B',
    palpebra: '#3A2C46',
    sobrancelha: '#8E819F',
    nariz: '#BFAACF',
    boca: '#5B2234',
    lingua: '#D9677A',
    orelhaDentro: '#E6D3E8',
  };

  const POSE_PADRAO = () => ({
    x: 0, y: 0, escala: 1,
    vira: 0,          // giro da cabeça (-1..1): o rosto desliza pela cabeça redonda, como no ref
    corpoVira: 0,     // giro do corpo (-1..1) para 3/4
    costas: false,
    inclina: 0,       // tronco
    respira: 0,       // 0..1
    pulo: 0,
    cabeca: { rot: 0, olharX: 0, olharY: 0, palpebra: 0.38, piscar: 0, sobrE: { ang: 0.12, alt: 0 }, sobrD: { ang: 0.12, alt: 0 }, boca: 'emburrada', presa: true },
    bracoE: { ombro: 0.12, cotovelo: 0.5, mao: 'bolso' },
    bracoD: { ombro: 0.12, cotovelo: 0.5, mao: 'bolso' },
    pernaE: { quadril: 0.04, joelho: 0 },
    pernaD: { quadril: 0.04, joelho: 0 },
    orelhas: 0,       // balanço das orelhas
    borda: '#B27BFF', bordaForca: 0.5, bordaDir: [1, 0], // luz de borda do cenário
    luzDir: [-1, 0.5], // de onde vem a sombra (lado escuro)
  });

  const mesclar = (a, b) => {
    const o = Array.isArray(a) ? a.slice() : { ...a };
    for (const k in b) {
      if (b[k] && typeof b[k] === 'object' && !Array.isArray(b[k]) && a[k] && typeof a[k] === 'object') o[k] = mesclar(a[k], b[k]);
      else o[k] = b[k];
    }
    return o;
  };

  // ---------------- mãos ----------------
  // mão peluda de 4 dedos (como as luvas detalhadas do ref, mas de pelo). Desenhada apontando pra baixo (+y).
  function mao(ctx, tipo, lado, op) {
    const cor = COR.pelo, cc = E.contorno(cor), lw = 4.5;
    ctx.save();
    if (lado < 0) ctx.scale(-1, 1);
    if (tipo === 'punho') {
      const p = new Path2D('M-24,-6 C-28,14 -22,34 0,36 C22,36 30,18 27,-4 C20,-14 -16,-16 -24,-6Z');
      E.peca(ctx, p, { cor, linha: lw, caixa: [-30, -20, 60, 60], desloc: 7, borda: op.borda, bordaForca: op.bordaForca * 0.7, bordaDir: op.bordaDir });
      ctx.strokeStyle = cc; ctx.lineWidth = 3.5; ctx.lineCap = 'round';
      ctx.beginPath();
      [-12, 0, 12].forEach((x) => { ctx.moveTo(x, 18); ctx.lineTo(x + 1, 32); });
      ctx.moveTo(-22, 6); ctx.quadraticCurveTo(-6, 16, 8, 10);
      ctx.stroke();
    } else {
      // aberta / aponta / acena
      const dedos = tipo === 'aponta'
        ? [[-4, 58, 0.0, 9], [10, 26, 0.5, 8], [20, 24, 0.75, 8], [-20, 22, -0.9, 9]]
        : [[-15, 46, -0.18, 9], [-2, 52, -0.03, 9], [11, 48, 0.12, 9], [22, 38, 0.32, 8], [-24, 30, -0.95, 9]];
      // passada 1: contorno de dedos e palma juntos
      const palma = new Path2D('M-24,-8 C-28,10 -24,28 -4,32 C16,34 28,22 27,4 C26,-10 -18,-18 -24,-8Z');
      const desenharDedos = (w, c) => {
        ctx.strokeStyle = c; ctx.lineCap = 'round';
        for (const [x, len, a, wd] of dedos) {
          ctx.lineWidth = wd * 2 + w;
          ctx.beginPath();
          ctx.moveTo(x, 18);
          ctx.lineTo(x + Math.sin(a) * len, 18 + Math.cos(a) * len);
          ctx.stroke();
        }
      };
      desenharDedos(lw * 2, cc);
      ctx.strokeStyle = cc; ctx.lineWidth = lw * 2; ctx.stroke(palma);
      desenharDedos(0, cor);
      E.peca(ctx, palma, { cor, linha: lw, soRecheio: true, caixa: [-30, -20, 60, 60], desloc: 7, borda: op.borda, bordaForca: op.bordaForca * 0.7, bordaDir: op.bordaDir });
      // dobrinhas dos dedos
      ctx.strokeStyle = E.sombra(cor, 0.35); ctx.lineWidth = 2.5;
      for (const [x, len, a] of dedos.slice(0, 3)) {
        const t = 0.55;
        const px = x + Math.sin(a) * len * t, py = 18 + Math.cos(a) * len * t;
        ctx.beginPath(); ctx.moveTo(px - 5, py); ctx.lineTo(px + 5, py); ctx.stroke();
      }
    }
    ctx.restore();
  }

  // ---------------- cabeça ----------------
  // x do traço do rosto depois do giro (projeção cilíndrica): o rosto desliza na cabeça redonda
  const giro = (x, v) => {
    const a = Math.asin(E.clamp(x / R, -1, 1)) + v * 0.95;
    return { x: R * Math.sin(a), c: Math.cos(a) };
  };

  function olho(ctx, cx, cy, esc, c, k, lado) {
    if (c < 0.2) return;
    const sx = esc * Math.min(1, c * 1.1);
    const fech = E.clamp(Math.max(k.palpebra, k.piscar), 0, 1);
    ctx.save();
    ctx.translate(cx, cy);
    ctx.scale(sx, 1);
    if (fech > 0.92) {
      // olho fechado em arco (como o piscar do monge no ref)
      ctx.strokeStyle = COR.palpebra; ctx.lineWidth = 5; ctx.lineCap = 'round';
      ctx.beginPath();
      if (k.boca === 'sorriso' || k.feliz) { ctx.moveTo(-15, 4); ctx.quadraticCurveTo(0, -10, 15, 4); }
      else { ctx.moveTo(-16, 0); ctx.quadraticCurveTo(0, 9, 16, 0); }
      ctx.stroke();
    } else {
      const branco = E.elipse(0, 0, 16, 16);
      ctx.fillStyle = '#fff'; ctx.fill(branco);
      ctx.save(); ctx.clip(branco);
      const ox = E.clamp(k.olharX, -1, 1) * 6, oy = E.clamp(k.olharY, -1, 1) * 5;
      ctx.fillStyle = COR.iris; ctx.beginPath(); ctx.arc(ox, oy + 1, 11, 0, 7); ctx.fill();
      ctx.strokeStyle = '#C98A1C'; ctx.lineWidth = 2.5; ctx.stroke();
      ctx.fillStyle = COR.pupila; ctx.beginPath(); ctx.ellipse(ox, oy + 1, 4.2, 6, 0, 0, 7); ctx.fill();
      ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(ox + 3.5, oy - 3, 2.6, 0, 7); ctx.fill();
      // pálpebra de cima (pelo) cobre a fração "fech"
      const yl = -16 + 32 * fech;
      ctx.fillStyle = COR.pelo;
      ctx.beginPath(); ctx.moveTo(-20, -20); ctx.lineTo(20, -20); ctx.lineTo(20, yl - 2); ctx.quadraticCurveTo(0, yl + 5, -20, yl - 2); ctx.closePath(); ctx.fill();
      ctx.restore();
      ctx.strokeStyle = E.contorno(COR.pelo, 0.45); ctx.lineWidth = 2.5; ctx.stroke(branco);
      // linha da pálpebra (grossa, dá a cara de tédio)
      const yl2 = -16 + 32 * fech;
      ctx.strokeStyle = COR.palpebra; ctx.lineWidth = 5.5; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(-17, yl2 + 1); ctx.quadraticCurveTo(0, yl2 - 5 + fech * 6, 18, yl2 - 1); ctx.lineTo(21, yl2 - 4); ctx.stroke();
    }
    // marcas pretas embaixo dos olhos (assinatura do design)
    ctx.fillStyle = COR.marca;
    ctx.beginPath(); ctx.moveTo(-6, 17); ctx.lineTo(0, 17); ctx.lineTo(-5, 42); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.moveTo(6, 16); ctx.lineTo(10, 16); ctx.lineTo(9, 32); ctx.closePath(); ctx.fill();
    ctx.restore();
  }

  function sobrancelha(ctx, cx, cy, c, s, lado) {
    if (c < 0.2) return;
    ctx.save();
    ctx.translate(cx, cy - s.alt * 10);
    ctx.scale(Math.min(1, c * 1.1), 1);
    ctx.rotate(s.ang * lado);
    ctx.strokeStyle = COR.sobrancelha; ctx.lineWidth = 10; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(-15, 1); ctx.quadraticCurveTo(0, -4, 15, 1); ctx.stroke();
    ctx.restore();
  }

  function boca(ctx, x, y, tipo, c, presa) {
    ctx.save();
    ctx.translate(x, y);
    ctx.scale(Math.max(0.5, c), 1);
    ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    const lc = '#3A2436';
    const aberta = (rx, ry, dentes = true, lingua = true) => {
      const p = E.elipse(0, 0, rx, ry);
      ctx.fillStyle = COR.boca; ctx.fill(p);
      ctx.save(); ctx.clip(p);
      if (lingua) { ctx.fillStyle = COR.lingua; ctx.beginPath(); ctx.ellipse(0, ry * 0.85, rx * 0.8, ry * 0.6, 0, 0, 7); ctx.fill(); }
      if (dentes) { ctx.fillStyle = '#fff'; ctx.fillRect(-rx, -ry, rx * 2, ry * 0.42); }
      ctx.restore();
      ctx.strokeStyle = lc; ctx.lineWidth = 3; ctx.stroke(p);
    };
    switch (tipo) {
      case 'fechada':
        ctx.strokeStyle = lc; ctx.lineWidth = 4.5;
        ctx.beginPath(); ctx.moveTo(-11, 0); ctx.quadraticCurveTo(0, 2, 11, 0); ctx.stroke(); break;
      case 'emburrada':
        ctx.strokeStyle = lc; ctx.lineWidth = 4.5;
        ctx.beginPath(); ctx.moveTo(-14, 4); ctx.quadraticCurveTo(-7, -3, 0, 1); ctx.quadraticCurveTo(7, -3, 14, 4); ctx.stroke();
        if (presa) { ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.moveTo(4, 0); ctx.lineTo(7, 9); ctx.lineTo(10, -1); ctx.closePath(); ctx.fill(); ctx.lineWidth = 2; ctx.stroke(); }
        break;
      case 'p': aberta(8, 5.5, true, false); break;
      case 'm': aberta(10, 9); break;
      case 'g': aberta(12, 14); break;
      case 'o': aberta(7, 8, false, true); break;
      case 'grito': aberta(17, 20); break;
      case 'sorriso':
        ctx.strokeStyle = lc; ctx.lineWidth = 4.5;
        ctx.beginPath(); ctx.moveTo(-13, -3); ctx.quadraticCurveTo(0, 10, 13, -3); ctx.stroke(); break;
      case 'sorrisoLado':
        ctx.strokeStyle = lc; ctx.lineWidth = 4.5;
        ctx.beginPath(); ctx.moveTo(-12, 2); ctx.quadraticCurveTo(2, 5, 13, -5); ctx.stroke();
        if (presa) { ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.moveTo(3, 3); ctx.lineTo(6, 11); ctx.lineTo(9, 1); ctx.closePath(); ctx.fill(); ctx.lineWidth = 2; ctx.stroke(); }
        break;
      case 'dentes': // raiva: boca de dentes cerrados com cantos pra baixo
        {
          const p = new Path2D('M-16,4 C-10,-6 10,-6 16,4 C8,10 -8,10 -16,4Z');
          ctx.fillStyle = '#fff'; ctx.fill(p);
          ctx.strokeStyle = lc; ctx.lineWidth = 3.5; ctx.stroke(p);
          ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-14, 3); ctx.lineTo(14, 3); [-7, 0, 7].forEach((x) => { ctx.moveTo(x, -3); ctx.lineTo(x, 8); }); ctx.stroke();
        }
        break;
    }
    ctx.restore();
  }

  // Cabelo: "touca" fofa sobre a cabeça redonda (como os cabelos-touca do ref), silhueta em ondas arredondadas,
  // franja de mechas curvas acima dos olhos, mechas laterais e uma antena. Feito pra ficar bonitinho.
  function caminhoCabelo(v) {
    // desenhado à mão: topo em ondas grandes e macias + franja de mechas curvas varridas pra esquerda
    const o = v * 16;
    const X = (x) => x + o * (1 - Math.abs(x) / 160);
    const d = [
      ['M', -110, 6],
      ['Q', -130, -44, -104, -82], ['Q', -100, -122, -60, -128], ['Q', -32, -154, 4, -142],
      ['Q', 42, -156, 68, -126], ['Q', 104, -120, 108, -80], ['Q', 130, -42, 110, 6],
      ['Q', 98, -30, 74, -44], ['Q', 76, -16, 46, -6],
      ['Q', 52, -34, 28, -50], ['Q', 24, -18, -12, -2],
      ['Q', -8, -32, -34, -48], ['Q', -40, -20, -66, -8],
      ['Q', -64, -34, -86, -42], ['Q', -96, -16, -110, 6],
    ];
    const p = new Path2D();
    for (const c of d) {
      if (c[0] === 'M') p.moveTo(X(c[1]), c[2]);
      else p.quadraticCurveTo(X(c[1]), c[2], X(c[3]), c[4]);
    }
    p.closePath();
    return p;
  }

  function mechaLateral(lado, v) {
    const p = new Path2D();
    const s = lado;
    const ox = s * 98 + v * 10;
    p.moveTo(ox - s * 10, -34);
    p.quadraticCurveTo(ox + s * 16, 6, ox + s * 4, 52);
    p.quadraticCurveTo(ox - s * 2, 20, ox - s * 16, 0);
    p.closePath();
    return p;
  }

  function chifre(lado) {
    const s = lado;
    const p = new Path2D();
    p.moveTo(s * 38, -88);
    p.bezierCurveTo(s * 50, -138, s * 92, -166, s * 120, -156);
    p.bezierCurveTo(s * 98, -150, s * 82, -128, s * 76, -100);
    p.bezierCurveTo(s * 72, -86, s * 70, -78, s * 68, -70);
    p.closePath();
    return p;
  }

  function orelha(lado, bal) {
    const s = lado;
    const p = new Path2D();
    // presa na lateral da cabeça, cai pra fora e pra baixo (orelha comprida de bode)
    p.moveTo(s * 72, -46);
    p.bezierCurveTo(s * 132, -40, s * 162, 10, s * 160, 74);
    p.bezierCurveTo(s * 158, 112, s * 130, 122, s * 116, 96);
    p.bezierCurveTo(s * 102, 64, s * 96, 20, s * 70, 6);
    p.closePath();
    return { p, ang: s * (0.05 + bal * 0.12) };
  }

  function cabeca(ctx, k, v, op, costas) {
    const bordaOp = { borda: op.borda, bordaForca: op.bordaForca, bordaDir: op.bordaDir };
    // orelhas (atrás da cabeça). No giro, a do lado pra onde ele vira vai pra trás.
    for (const lado of [-1, 1]) {
      const { p, ang } = orelha(lado, op.orelhas);
      ctx.save();
      const desl = v * 40 * (lado === Math.sign(v) ? 1.0 : 0.6);
      ctx.translate(lado * 72 - desl * 0.4, -40);
      ctx.rotate(ang);
      ctx.translate(-lado * 72, 40);
      E.peca(ctx, p, { cor: COR.pelo, linha: 3.6, caixa: [-170, -60, 340, 190], desloc: 14, sombraDir: [lado, 0.3], ...bordaOp });
      if (!costas) {
        const dentro = new Path2D();
        dentro.moveTo(lado * 86, -26); dentro.bezierCurveTo(lado * 128, -14, lado * 142, 30, lado * 140, 72);
        dentro.bezierCurveTo(lado * 132, 92, lado * 122, 84, lado * 116, 62);
        dentro.bezierCurveTo(lado * 108, 30, lado * 104, 4, lado * 86, -26);
        ctx.fillStyle = COR.orelhaDentro; ctx.globalAlpha = 0.75; ctx.fill(dentro); ctx.globalAlpha = 1;
      }
      ctx.restore();
    }
    // chifres (a base fica escondida pela cabeça e pelo cabelo)
    for (const lado of [-1, 1]) {
      ctx.save();
      ctx.translate(v * 14, 0);
      const p = chifre(lado);
      E.peca(ctx, p, { cor: COR.chifre, linha: 3.6, caixa: [-130, -170, 260, 110], desloc: 10, sombraDir: [lado, 0.5], ...bordaOp });
      ctx.save(); ctx.clip(p);
      ctx.strokeStyle = E.contorno(COR.chifre, 0.4); ctx.lineWidth = 3.5; ctx.lineCap = 'round';
      for (const t of [0.3, 0.52, 0.72]) {
        const x = lado * E.lerp(50, 104, t), y = E.lerp(-104, -150, t);
        ctx.beginPath(); ctx.moveTo(x - lado * 16, y - 10); ctx.quadraticCurveTo(x, y + 4, x + lado * 14, y + 14); ctx.stroke();
      }
      ctx.restore();
      ctx.restore();
    }
    // a cabeça: círculo perfeito
    const cab = E.elipse(0, 0, R, R);
    E.peca(ctx, cab, { cor: COR.pelo, linha: 3.6, caixa: [-R, -R, 2 * R, 2 * R], desloc: 22, sombraDir: op.luzDir, sombraForca: 0.8, textura: 0.05, ...bordaOp });
    if (!costas) {
      // rosto
      const gE = giro(-33, v), gD = giro(33, v), gN = giro(0, v);
      const sob = k.sobrE, sod = k.sobrD;
      olho(ctx, gE.x, 14, 1, gE.c, k, -1);
      olho(ctx, gD.x, 14, 1, gD.c, k, 1);
      // nariz
      ctx.save();
      ctx.translate(gN.x, 44); ctx.scale(Math.max(0.5, gN.c), 1);
      const n = new Path2D('M-9,-4 C-4,-8 4,-8 9,-4 C8,3 3,7 0,8 C-3,7 -8,3 -9,-4Z');
      ctx.fillStyle = COR.nariz; ctx.fill(n); ctx.strokeStyle = E.contorno(COR.nariz, 0.45); ctx.lineWidth = 2.5; ctx.stroke(n);
      ctx.restore();
      boca(ctx, giro(0, v).x, 68, k.boca, gN.c, k.presa);
      // pontinhas bagunçadas saindo da silhueta (ficam atrás da touca)
      for (const [bx, by, tx, ty, w] of [[-90, -98, -124, -116, 20], [84, -106, 116, -126, 19], [98, -66, 128, -66, 15]]) {
        const o2 = v * 16;
        const dx = tx - bx, dy = ty - by, L = Math.hypot(dx, dy), nx = -dy / L * w, ny = dx / L * w;
        const t = new Path2D();
        t.moveTo(bx + nx + o2, by + ny); t.quadraticCurveTo(bx + dx * 0.6 + nx * 0.9 + o2, by + dy * 0.6 + ny * 0.9 + 6, tx + o2, ty);
        t.quadraticCurveTo(bx + dx * 0.5 - nx * 0.6 + o2, by + dy * 0.5 - ny * 0.6, bx - nx + o2, by - ny); t.closePath();
        E.peca(ctx, t, { cor: COR.cabelo, linha: 3.4, caixa: [-150, -160, 300, 120], desloc: 6, sombraDir: [0, -1], corSombra: COR.cabeloSombra, ...bordaOp });
      }
      // cabelo por cima da testa
      const cp = caminhoCabelo(v);
      E.peca(ctx, cp, { cor: COR.cabelo, linha: 3.6, caixa: [-130, -140, 260, 130], desloc: 12, sombraDir: [0, -1], sombraForca: 0.9, corSombra: COR.cabeloSombra, ...bordaOp });
      // fios e brilho (clip dentro do cabelo)
      ctx.save(); ctx.clip(cp);
      ctx.strokeStyle = COR.cabeloSombra; ctx.lineWidth = 5; ctx.lineCap = 'round';
      const off = v * 16;
      ctx.lineWidth = 4;
      [[-50, -100, -58, -30], [30, -112, 14, -34]].forEach(([a, b, c2, d]) => {
        ctx.beginPath(); ctx.moveTo(a + off, b); ctx.quadraticCurveTo((a + c2) / 2 + 14 + off, (b + d) / 2, c2 + off, d); ctx.stroke();
      });
      // anel de brilho (fofo, estilo anime) quebrado em tracinhos
      ctx.strokeStyle = 'rgba(255,255,255,0.95)'; ctx.lineWidth = 7;
      [[-70, -92, -44, -108], [-30, -116, 0, -120], [14, -120, 40, -112]].forEach(([a, b, c2, d]) => {
        ctx.beginPath(); ctx.moveTo(a + off, b); ctx.quadraticCurveTo((a + c2) / 2 + off, Math.min(b, d) - 6, c2 + off, d); ctx.stroke();
      });
      ctx.restore();
      sobrancelha(ctx, gE.x, -12, gE.c, sob, -1);
      sobrancelha(ctx, gD.x, -12, gD.c, sod, 1);
    } else {
      // de costas: o cabelo cobre a cabeça inteira, com pontas na nuca
      const p = new Path2D();
      p.moveTo(-112, -10);
      p.bezierCurveTo(-120, -90, -60, -134, 0, -134);
      p.bezierCurveTo(60, -134, 120, -90, 112, -10);
      [[96, 40], [70, 18], [50, 64], [24, 30], [0, 72], [-24, 30], [-50, 64], [-70, 18], [-96, 40]].forEach(([x, y], i, arr) => {
        const [px, py] = i === 0 ? [112, -10] : arr[i - 1];
        p.quadraticCurveTo((px + x) / 2, (py + y) / 2 + (i % 2 ? 14 : -6), x, y);
      });
      p.quadraticCurveTo(-104, 20, -112, -10);
      p.closePath();
      E.peca(ctx, p, { cor: COR.cabelo, linha: 5, caixa: [-130, -140, 260, 220], desloc: 12, sombraDir: op.luzDir, corSombra: COR.cabeloSombra, ...bordaOp });
      ctx.save(); ctx.clip(p);
      ctx.strokeStyle = COR.cabeloSombra; ctx.lineWidth = 5; ctx.lineCap = 'round';
      [[-50, -100, -40, 30], [0, -110, 0, 40], [50, -100, 40, 30]].forEach(([a, b, c2, d]) => { ctx.beginPath(); ctx.moveTo(a, b); ctx.quadraticCurveTo(a * 1.2, (b + d) / 2, c2, d); ctx.stroke(); });
      ctx.restore();
    }
    // antena (ahoge)
    ctx.save();
    ctx.translate(v * 10, 0);
    const ah = new Path2D('M6,-118 C10,-160 46,-176 58,-158 C68,-144 50,-132 40,-146');
    ctx.lineCap = 'round';
    ctx.strokeStyle = E.contorno(COR.cabelo); ctx.lineWidth = 17.2; ctx.stroke(ah);
    ctx.strokeStyle = COR.cabelo; ctx.lineWidth = 10; ctx.stroke(ah);
    ctx.restore();
  }

  // ---------------- corpo ----------------
  const OMBRO_Y = -700, QUADRIL_Y = -430, PESCOCO_Y = -716, CAB_ESC = 1.3, CAB_Y = 128;

  function camiseta(corpoVira) {
    // oversized, barra rasgada
    const p = new Path2D();
    const w = 150, wb = 152;
    p.moveTo(-w + 26, OMBRO_Y - 14);
    p.quadraticCurveTo(0, OMBRO_Y - 34, w - 26, OMBRO_Y - 14);
    p.quadraticCurveTo(w + 6, OMBRO_Y - 6, w + 4, OMBRO_Y + 40);
    p.bezierCurveTo(w - 2, -560, wb + 4, -460, wb, -404);
    const dentes = [[128, -380], [106, -400], [82, -374], [56, -398], [30, -370], [4, -394], [-22, -368], [-48, -396], [-74, -372], [-100, -398], [-124, -376], [-wb, -400]];
    dentes.forEach(([x, y]) => p.lineTo(x, y));
    p.bezierCurveTo(-wb - 4, -460, -w + 2, -560, -w - 4, OMBRO_Y + 40);
    p.quadraticCurveTo(-w - 6, OMBRO_Y - 6, -w + 26, OMBRO_Y - 14);
    p.closePath();
    return p;
  }

  function perna(ctx, lado, k, op, passada) {
    const hx = lado * 62, hy = QUADRIL_Y;
    const a1 = k.quadril * lado, a2 = a1 - k.joelho * lado;
    const L1 = 215, L2 = 205;
    const kx = hx + Math.sin(a1) * L1, ky = hy + Math.cos(a1) * L1;
    const fx = kx + Math.sin(a2) * L2, fy = ky + Math.cos(a2) * L2;
    if (passada === 'pata' || passada === 'tudo') {
      // pata (pé de bode peludo, com 2 dedos marcados)
      ctx.save();
      ctx.translate(fx, fy);
      const p = new Path2D('M-58,6 C-62,-26 -34,-40 0,-40 C34,-40 64,-28 62,4 C60,22 -56,22 -58,6Z');
      E.peca(ctx, p, { cor: COR.pelo, linha: 5, caixa: [-64, -40, 128, 60], desloc: 10, borda: op.borda, bordaForca: op.bordaForca, bordaDir: op.bordaDir });
      ctx.strokeStyle = E.contorno(COR.pelo); ctx.lineWidth = 4; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(-18, -14); ctx.lineTo(-20, 16); ctx.moveTo(20, -14); ctx.lineTo(22, 16); ctx.stroke();
      ctx.restore();
    }
    if (passada === 'calca' || passada === 'tudo') {
      // calça cargo larga: coxa + canela em duas passadas, barra amontoada por cima da pata
      const pts = [[hx, hy], [kx, ky], [fx, fy - 46]];
      E.tubo(ctx, pts, [130, 138], COR.calca, { linha: 5, ladoSombra: -lado, corContorno: '#121016' });
      // bolso cargo na lateral da coxa
      ctx.save();
      ctx.translate(E.lerp(hx, kx, 0.72) + lado * 46, E.lerp(hy, ky, 0.72));
      ctx.rotate(-a1 * 0.9);
      const bolso = new Path2D('M-26,-34 L26,-34 L24,40 L-24,40 Z');
      E.peca(ctx, bolso, { cor: COR.calca, linha: 4, corContorno: '#121016', caixa: [-26, -34, 52, 74], desloc: 6 });
      const aba = new Path2D('M-30,-42 L30,-42 L28,-12 L-28,-12 Z');
      E.peca(ctx, aba, { cor: E.luz(COR.calca, 0.08), linha: 4, corContorno: '#121016', caixa: [-30, -42, 60, 30], desloc: 5 });
      ctx.fillStyle = COR.rebite;
      [-18, 18].forEach((x) => { ctx.beginPath(); ctx.arc(x, -26, 4.5, 0, 7); ctx.fill(); });
      ctx.restore();
      // barra amontoada
      ctx.save();
      ctx.translate(fx, fy - 40);
      ctx.rotate(-a2);
      const barra = new Path2D('M-78,-26 C-60,-34 60,-34 78,-26 C84,-6 82,10 76,18 C40,26 -40,26 -76,18 C-82,8 -84,-8 -78,-26Z');
      E.peca(ctx, barra, { cor: COR.calca, linha: 5, corContorno: '#121016', caixa: [-80, -34, 160, 60], desloc: 8, borda: op.borda, bordaForca: op.bordaForca * 0.6, bordaDir: op.bordaDir });
      ctx.strokeStyle = '#121016'; ctx.lineWidth = 3.5; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(-50, -8); ctx.quadraticCurveTo(-36, 2, -20, -4); ctx.moveTo(14, -2); ctx.quadraticCurveTo(30, 6, 48, -6); ctx.stroke();
      ctx.restore();
      // dobras da calça
      ctx.strokeStyle = 'rgba(10,8,14,0.7)'; ctx.lineWidth = 3.5;
      ctx.beginPath();
      ctx.moveTo(E.lerp(hx, kx, 0.85) - lado * 20, E.lerp(hy, ky, 0.85)); ctx.quadraticCurveTo(kx, ky + 10, E.lerp(kx, fx, 0.2) + lado * 16, E.lerp(ky, fy, 0.2));
      ctx.stroke();
    }
    return { kx, ky, fx, fy };
  }

  function braco(ctx, lado, k, op, cv, parte = 'tudo') {
    const sx = lado * (138 - Math.abs(cv) * 26), sy = OMBRO_Y + 18;
    const a1 = k.ombro * lado;
    const a2 = a1 - k.cotovelo * lado;
    const L1 = 165, L2 = k.mao === 'bolso' ? 118 : 160;
    const ex = sx + Math.sin(a1) * L1, ey = sy + Math.cos(a1) * L1;
    const hx = ex + Math.sin(a2) * L2, hy = ey + Math.cos(a2) * L2;
    const fim = { sx, sy, ex, ey, hx, hy };
    if (parte !== 'manga') {
    // braço de pelo (tubo)
    E.tubo(ctx, [[sx, sy], [ex, ey], [hx, hy]], [58, 54], COR.pelo, { linha: 5, ladoSombra: -lado });
    }
    if (parte === 'pelo') return fim;
    if (op.borda && k.mao !== 'bolso') {
      ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = op.bordaForca * 0.5;
      ctx.strokeStyle = op.borda; ctx.lineWidth = 5; ctx.lineCap = 'round';
      const o = (op.bordaDir?.[0] ?? 1) * 24;
      ctx.beginPath(); ctx.moveTo(sx + o, sy + 60); ctx.lineTo(ex + o, ey); ctx.lineTo(hx + o, hy); ctx.stroke(); ctx.restore();
    }
    // manga larga e rasgada, gira com o ombro
    ctx.save();
    ctx.translate(sx, sy);
    ctx.rotate(-a1);
    const m = new Path2D();
    op = { ...op, bordaDir: [op.bordaDir[0] * Math.cos(a1) - op.bordaDir[1] * Math.sin(a1), op.bordaDir[0] * Math.sin(a1) + op.bordaDir[1] * Math.cos(a1)] };
    m.moveTo(-lado * 42, -40);
    m.quadraticCurveTo(lado * 30, -48, lado * 52, -6);
    m.lineTo(lado * 56, 118);
    [[40, 104], [28, 126], [14, 106], [0, 128], [-14, 106], [-28, 124], [-42, 104], [-52, 116]].forEach(([x, y]) => m.lineTo(lado * x, y));
    m.lineTo(-lado * 50, 10);
    m.closePath();
    E.peca(ctx, m, { cor: COR.camisa, linha: 5, corContorno: '#110d15', caixa: [-60, -50, 120, 180], desloc: 12, sombraDir: [-lado, 0.3], borda: op.borda, bordaForca: op.bordaForca, bordaDir: op.bordaDir });
    // rasgo na manga (aparece o pelo)
    if (lado > 0) {
      const r = new Path2D('M18,46 L26,36 L34,48 L42,40 L38,62 L24,64 Z');
      ctx.fillStyle = COR.peloSombra; ctx.fill(r); ctx.strokeStyle = '#110d15'; ctx.lineWidth = 3; ctx.stroke(r);
    }
    ctx.strokeStyle = 'rgba(8,6,12,.75)'; ctx.lineWidth = 3.5; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(lado * 10, 20); ctx.quadraticCurveTo(lado * 20, 60, lado * 12, 96); ctx.stroke();
    ctx.restore();
    // objeto segurado (papel, espada...) desenhado atrás dos dedos
    const seg = op.segura?.[lado > 0 ? 'D' : 'E'];
    if (seg && k.mao !== 'bolso') { ctx.save(); ctx.translate(hx, hy); ctx.rotate(-a2 + (k.giroMao || 0) * lado); seg(ctx, lado); ctx.restore(); }
    // mão
    if (k.mao !== 'bolso') {
      ctx.save();
      ctx.translate(hx, hy);
      ctx.rotate(-a2 + (k.giroMao || 0) * lado);
      mao(ctx, k.mao, lado, op);
      ctx.restore();
    }
    return fim;
  }

  // ---------------- personagem inteiro ----------------
  function desenhar(ctx, poseParcial = {}) {
    const P = mesclar(POSE_PADRAO(), poseParcial);
    const cv = P.corpoVira;
    const op = { borda: P.borda, bordaForca: P.bordaForca, bordaDir: P.bordaDir, luzDir: P.luzDir, orelhas: P.orelhas, segura: poseParcial.segura };
    ctx.save();
    ctx.translate(P.x, P.y - P.pulo);
    ctx.scale(P.escala, P.escala);
    // sombra de contato no chão
    ctx.save();
    ctx.fillStyle = 'rgba(0,0,0,0.35)';
    ctx.beginPath(); ctx.ellipse(0, 6 + P.pulo / P.escala, 190 * (1 - Math.min(0.5, P.pulo / 800)), 30, 0, 0, 7); ctx.fill();
    ctx.restore();

    const resp = Math.sin(P.respira * Math.PI * 2) * 0.5 + 0.5;
    // pernas: patas primeiro, depois as calças por cima
    perna(ctx, -1, P.pernaE, op, 'pata');
    perna(ctx, 1, P.pernaD, op, 'pata');
    perna(ctx, -1, P.pernaE, op, 'calca');
    perna(ctx, 1, P.pernaD, op, 'calca');

    // tronco gira/inclina a partir do quadril
    ctx.save();
    ctx.translate(0, QUADRIL_Y);
    ctx.rotate(P.inclina);
    ctx.scale(1 - Math.abs(cv) * 0.16, 1 + resp * 0.012);
    ctx.translate(0, -QUADRIL_Y);

    const ladoLonge = cv > 0.05 ? -1 : cv < -0.05 ? 1 : 0;
    // braço de trás (no 3/4) fica atrás do tronco
    if (ladoLonge) braco(ctx, ladoLonge, ladoLonge < 0 ? P.bracoE : P.bracoD, op, cv);

    // pescoço
    const pes = new Path2D('M-34,-760 L34,-760 L38,-700 C14,-690 -14,-690 -38,-700 Z');
    E.peca(ctx, pes, { cor: COR.pelo, linha: 5, caixa: [-40, -760, 80, 70], sombraForca: 1.2, desloc: 18, sombraDir: [0, -1] });

    for (const lado of [-1, 1]) {
      const k = lado < 0 ? P.bracoE : P.bracoD;
      if (k.mao === 'bolso' && lado !== ladoLonge) braco(ctx, lado, k, op, cv, 'pelo');
    }
    const cam = camiseta(cv);
    E.peca(ctx, cam, { cor: COR.camisa, linha: 5, corContorno: '#110d15', caixa: [-160, -730, 320, 360], desloc: 30, sombraDir: P.luzDir, borda: P.borda, bordaForca: P.bordaForca, bordaDir: P.bordaDir, textura: 0.1 });
    // dobras e detalhes da camiseta
    ctx.save(); ctx.clip(cam);
    ctx.strokeStyle = 'rgba(8,6,12,0.75)'; ctx.lineWidth = 4; ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(-56, -640); ctx.quadraticCurveTo(-44, -560, -62, -490);
    ctx.moveTo(60, -630); ctx.quadraticCurveTo(48, -560, 70, -500);
    ctx.moveTo(-90, -440); ctx.quadraticCurveTo(-30, -420, 20, -432);
    ctx.moveTo(40, -470); ctx.quadraticCurveTo(80, -452, 118, -462);
    ctx.stroke();
    ctx.restore();
    // gola
    ctx.strokeStyle = '#110d15'; ctx.lineWidth = 9; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(-46, -712); ctx.quadraticCurveTo(0, -680, 46, -712); ctx.stroke();
    ctx.strokeStyle = '#4A405A'; ctx.lineWidth = 4;
    ctx.beginPath(); ctx.moveTo(-44, -702); ctx.quadraticCurveTo(0, -672, 44, -702); ctx.stroke();
    // rasgo no peito
    const rg = new Path2D('M70,-520 L80,-532 L90,-518 L100,-528 L96,-506 L82,-502 Z');
    ctx.fillStyle = COR.peloSombra; ctx.fill(rg); ctx.strokeStyle = '#110d15'; ctx.lineWidth = 3; ctx.stroke(rg);

    for (const lado of [-1, 1]) {
      if (lado === ladoLonge) continue;
      const k = lado < 0 ? P.bracoE : P.bracoD;
      braco(ctx, lado, k, op, cv, k.mao === 'bolso' ? 'manga' : 'tudo');
    }

    // cabeça (gira no pescoço)
    ctx.save();
    ctx.translate(0, PESCOCO_Y);
    ctx.rotate(P.cabeca.rot);
    ctx.translate(cv * 10, -CAB_Y - resp * 3);
    ctx.scale(CAB_ESC, CAB_ESC);
    cabeca(ctx, P.cabeca, P.vira, op, P.costas);
    ctx.restore();

    ctx.restore(); // tronco
    ctx.restore();
  }

  // ---------------- biblioteca de expressões (tiradas do ref) ----------------
  const EXPRESSOES = {
    tedio:      { palpebra: 0.42, sobrE: { ang: 0.1, alt: -0.2 }, sobrD: { ang: 0.1, alt: -0.2 }, boca: 'emburrada' },
    neutro:     { palpebra: 0.2, sobrE: { ang: 0, alt: 0 }, sobrD: { ang: 0, alt: 0 }, boca: 'fechada' },
    bravo:      { palpebra: 0.3, sobrE: { ang: -0.42, alt: -0.6 }, sobrD: { ang: -0.42, alt: -0.6 }, boca: 'dentes' },
    determinado:{ palpebra: 0.28, sobrE: { ang: -0.3, alt: -0.4 }, sobrD: { ang: -0.3, alt: -0.4 }, boca: 'fechada' },
    surpreso:   { palpebra: 0, sobrE: { ang: 0.18, alt: 1.1 }, sobrD: { ang: 0.18, alt: 1.1 }, boca: 'o' },
    assustado:  { palpebra: 0, sobrE: { ang: 0.4, alt: 0.9 }, sobrD: { ang: 0.4, alt: 0.9 }, boca: 'grito' },
    desconfiado:{ palpebra: 0.5, sobrE: { ang: -0.35, alt: -0.5 }, sobrD: { ang: 0.2, alt: 0.4 }, boca: 'fechada' },
    sorrisoLado:{ palpebra: 0.4, sobrE: { ang: 0.05, alt: 0.1 }, sobrD: { ang: -0.25, alt: -0.2 }, boca: 'sorrisoLado' },
    feliz:      { palpebra: 1, feliz: true, sobrE: { ang: 0.15, alt: 0.5 }, sobrD: { ang: 0.15, alt: 0.5 }, boca: 'sorriso' },
    triste:     { palpebra: 0.35, sobrE: { ang: 0.45, alt: 0.3 }, sobrD: { ang: 0.45, alt: 0.3 }, boca: 'fechada' },
    olhaCima:   { palpebra: 0.05, olharY: -1, sobrE: { ang: -0.1, alt: 0.3 }, sobrD: { ang: -0.1, alt: 0.3 }, boca: 'fechada' },
  };

  // bocas da fala (o ref troca a forma a cada 2–3 quadros, sem sincronia exata)
  const FALA = ['p', 'm', 'g', 'm', 'p', 'fechada', 'm', 'o', 'g', 'p'];
  function bocaFalando(quadro, semente = 0) {
    const i = Math.floor((quadro + semente * 7) / 2.5);
    let s = (i * 9301 + 49297 + semente * 233) % 233280;
    return FALA[Math.floor((s / 233280) * FALA.length)];
  }
  // piscar: ~4 quadros (meio, fechado, fechado, meio), a cada ~2,5–4 s
  function piscar(quadro, semente = 0) {
    const ciclo = 96 + (semente % 5) * 9;
    const f = (quadro + semente * 31) % ciclo;
    return [0, 0.6, 1, 1, 0.6][f] ?? 0;
  }

  window.Protagonista = { CENTRO_CABECA: -716 - 128, CAB_ESC: 1.3, desenhar, POSE_PADRAO, EXPRESSOES, bocaFalando, piscar, COR, mesclar };
})();
