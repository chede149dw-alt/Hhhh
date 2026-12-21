// Pedra no estilo do ref: rocha FACETADA (triângulos com tons diferentes, linhas finas escuras, pintinhas, trincas),
// blocos com espessura (face de cima clara, lateral escura), olho de pedra detalhado, correntes, lava brilhando,
// o guardião (cabeça de pedra gigante) e a caverna de lava em camadas.
(function () {
  const E = window.Estilo;
  const K = {};
  const rnd = (s) => { const v = Math.sin(s * 12.9898 + 78.233) * 43758.5453; return v - Math.floor(v); };
  const mix3 = (a, b, k) => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k];
  const css = (c, a = 1) => `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${a})`;
  K.rnd = rnd;

  // ---------- malha triangulada (grade com tremido + diagonal sorteada), guardada em cache ----------
  const _malhas = new Map();
  K.malha = (x, y, w, h, cel = 110, sem = 1) => {
    const chave = [x, y, w, h, cel, sem].map((v) => Math.round(v)).join(',');
    let m = _malhas.get(chave);
    if (m) return m;
    const nx = Math.ceil(w / cel) + 1, ny = Math.ceil(h / (cel * 0.87)) + 1;
    const pts = [];
    for (let j = 0; j <= ny; j++) for (let i = 0; i <= nx; i++) {
      const k = j * 1000 + i + sem * 7919;
      const jx = (rnd(k) - 0.5) * cel * 0.75, jy = (rnd(k + 0.5) - 0.5) * cel * 0.65;
      pts.push([x + i * cel + (j % 2 ? cel * 0.5 : 0) - cel * 0.5 + jx, y + j * cel * 0.87 + jy - cel * 0.4]);
    }
    const id = (i, j) => j * (nx + 1) + i;
    const tris = [];
    for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
      const a = id(i, j), b = id(i + 1, j), c = id(i, j + 1), d = id(i + 1, j + 1);
      const s = rnd(j * 313 + i * 17 + sem);
      const par = s > 0.5 ? [[a, b, d], [a, d, c]] : [[a, b, c], [b, d, c]];
      for (const t of par) tris.push({ v: t, r1: rnd(t[0] * 3.1 + t[1] + sem), r2: rnd(t[2] * 1.7 + sem * 2), ang: rnd(t[0] + t[2] * 5 + sem) * Math.PI * 2 });
    }
    m = { pts, tris, cores: new Map() };
    _malhas.set(chave, m);
    return m;
  };

  // pinta uma região (Path2D) como rocha facetada
  // op: caixa [x,y,w,h], cel, sem, cor, luz (ângulo de onde vem a luz), contraste, linha, contorno, corContorno, rachas, pintas
  K.facetas = (ctx, path, op = {}) => {
    const [bx, by, bw, bh] = op.caixa;
    const m = K.malha(bx, by, bw, bh, op.cel ?? 110, op.sem ?? 1);
    const base = E.hex(op.cor ?? '#6a5a56');
    const esc = E.hex(op.escuro ?? '#1d1418'), cla = E.hex(op.claro ?? '#d9a070');
    const luz = op.luz ?? -Math.PI / 2, ct = op.contraste ?? 1;
    const ck = (op.cor ?? '') + luz + ct + (op.claro ?? '') + (op.escuro ?? '');
    let cores = m.cores.get(ck);
    if (!cores) {
      cores = m.tris.map((t) => {
        let b = (t.r1 - 0.5) * 0.28 * ct + Math.cos(t.ang - luz) * 0.22 * ct;
        return css(b < 0 ? mix3(base, esc, -b * 1.4) : mix3(base, cla, b * 0.9));
      });
      m.cores.set(ck, cores);
    }
    ctx.save();
    ctx.clip(path);
    ctx.lineJoin = 'round';
    const P = m.pts;
    m.tris.forEach((t, i) => {
      const [a, b, c] = t.v;
      ctx.beginPath(); ctx.moveTo(P[a][0], P[a][1]); ctx.lineTo(P[b][0], P[b][1]); ctx.lineTo(P[c][0], P[c][1]); ctx.closePath();
      ctx.fillStyle = cores[i]; ctx.fill();
      ctx.strokeStyle = cores[i]; ctx.lineWidth = 1.2; ctx.stroke(); // fecha frestas de serrilhado
    });
    // linhas finas das facetas
    const corL = op.corLinha ?? css(mix3(base, esc, 0.75));
    ctx.strokeStyle = corL; ctx.globalAlpha = op.alfaLinha ?? 0.55; ctx.lineWidth = op.linha ?? 2.2;
    ctx.beginPath();
    m.tris.forEach((t) => { const [a, b, c] = t.v; if (t.r2 < 0.55) { ctx.moveTo(P[a][0], P[a][1]); ctx.lineTo(P[b][0], P[b][1]); } if (t.r1 < 0.45) { ctx.moveTo(P[b][0], P[b][1]); ctx.lineTo(P[c][0], P[c][1]); } });
    ctx.stroke();
    // trincas mais grossas + pintinhas
    ctx.globalAlpha = 0.85; ctx.lineWidth = (op.linha ?? 2.2) * 1.6;
    ctx.beginPath();
    m.tris.forEach((t) => {
      if (t.r2 > 1 - (op.rachas ?? 0.1)) {
        const [a, , c] = t.v, mx = (P[a][0] + P[c][0]) / 2, my = (P[a][1] + P[c][1]) / 2;
        ctx.moveTo(P[a][0] * 0.7 + mx * 0.3, P[a][1] * 0.7 + my * 0.3); ctx.lineTo(mx + (t.r1 - 0.5) * 20, my + 8); ctx.lineTo(P[c][0] * 0.6 + mx * 0.4, P[c][1] * 0.6 + my * 0.4);
      }
    });
    ctx.stroke();
    if (op.pintas !== false) {
      ctx.fillStyle = corL; ctx.globalAlpha = 0.5;
      const cel = op.cel ?? 110;
      m.tris.forEach((t) => {
        const [a, b, c] = t.v;
        for (let k = 0; k < 2; k++) {
          const u = rnd(t.r1 * 99 + k), v = rnd(t.r2 * 77 + k) * (1 - u);
          const px = P[a][0] + (P[b][0] - P[a][0]) * u + (P[c][0] - P[a][0]) * v, py = P[a][1] + (P[b][1] - P[a][1]) * u + (P[c][1] - P[a][1]) * v;
          ctx.beginPath(); ctx.arc(px, py, cel * 0.022 * (0.6 + rnd(t.r2 + k)), 0, 7); ctx.fill();
        }
      });
    }
    ctx.restore();
    // luz de borda do lado da luz + contorno
    if (op.borda) {
      ctx.save(); ctx.clip(path); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = op.bordaForca ?? 0.7;
      const w = op.bordaLargura ?? 14, dx = Math.cos(luz), dy = Math.sin(luz);
      const f = new Path2D(); f.addPath(path); f.addPath(path, new DOMMatrix([1, 0, 0, 1, -dx * w, -dy * w]));
      ctx.fillStyle = op.borda; ctx.fill(f, 'evenodd'); ctx.restore();
    }
    if (op.contorno !== 0) {
      ctx.save(); ctx.lineJoin = 'round'; ctx.strokeStyle = op.corContorno ?? css(mix3(base, esc, 0.85)); ctx.lineWidth = op.contorno ?? 7; ctx.stroke(path); ctx.restore();
    }
  };

  // ---------- bloco com espessura: face (pontos) + laterais até a face deslocada por d ----------
  K.bloco = (ctx, pts, d, op = {}) => {
    const base = E.hex(op.cor ?? '#7a6862'), esc = E.hex('#1a1216'), cla = E.hex(op.claro ?? '#f0b27a');
    const luz = op.luz ?? -Math.PI / 2, lx = Math.cos(luz), ly = Math.sin(luz);
    const q = pts.map((p) => [p[0] + d[0], p[1] + d[1]]);
    const cont = op.corContorno ?? css(mix3(base, esc, 0.85)), lw = op.linha ?? 5;
    // área assinada pra saber o lado de fora
    let area = 0; pts.forEach((p, i) => { const n = pts[(i + 1) % pts.length]; area += p[0] * n[1] - n[0] * p[1]; });
    const sg = area > 0 ? 1 : -1;
    ctx.save(); ctx.lineJoin = 'round';
    for (let i = 0; i < pts.length; i++) {
      const a = pts[i], b = pts[(i + 1) % pts.length], qa = q[i], qb = q[(i + 1) % pts.length];
      const ex = b[0] - a[0], ey = b[1] - a[1], L = Math.hypot(ex, ey) || 1;
      const nx = (ey / L) * sg, ny = (-ex / L) * sg; // normal para fora
      if (nx * d[0] + ny * d[1] > 0.0001) continue; // lateral escondida atrás da face
      const k = nx * lx + ny * ly;
      ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.lineTo(qb[0], qb[1]); ctx.lineTo(qa[0], qa[1]); ctx.closePath();
      ctx.fillStyle = css(k > 0 ? mix3(mix3(base, esc, 0.25), cla, k * 0.55) : mix3(base, esc, 0.35 - k * 0.35));
      ctx.fill(); ctx.strokeStyle = cont; ctx.lineWidth = lw; ctx.stroke();
    }
    const face = new Path2D(); q.forEach((p, i) => (i ? face.lineTo(p[0], p[1]) : face.moveTo(p[0], p[1]))); face.closePath();
    const xs = q.map((p) => p[0]), ys = q.map((p) => p[1]);
    const cx = Math.min(...xs), cy = Math.min(...ys), w = Math.max(...xs) - cx, h = Math.max(...ys) - cy;
    if (op.facetada) K.facetas(ctx, face, { caixa: [cx - 20, cy - 20, w + 40, h + 40], cel: op.cel ?? 60, sem: op.sem ?? 3, cor: op.cor, claro: op.claro, luz, contraste: 0.7, linha: 1.6, contorno: lw, corContorno: cont, rachas: 0.05, borda: op.borda, bordaLargura: op.bordaLargura ?? 8 });
    else {
      ctx.fillStyle = css(base); ctx.fill(face);
      if (op.borda) { ctx.save(); ctx.clip(face); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = 0.6; const f = new Path2D(); f.addPath(face); f.addPath(face, new DOMMatrix([1, 0, 0, 1, -lx * 9, -ly * 9])); ctx.fillStyle = op.borda; ctx.fill(f, 'evenodd'); ctx.restore(); }
      ctx.strokeStyle = cont; ctx.lineWidth = lw; ctx.stroke(face);
    }
    ctx.restore();
  };

  // ---------- lava / rachadura brilhante ----------
  const _lavas = new Map();
  const organica = (linhas, larg) => {
    const chave = JSON.stringify(linhas) + larg;
    if (_lavas.has(chave)) return _lavas.get(chave);
    const out = [];
    linhas.forEach((l, li) => {
      const nova = [];
      for (let k = 0; k < l.length - 1; k++) {
        const [ax, ay] = l[k], [bx, by] = l[k + 1], L = Math.hypot(bx - ax, by - ay), n = Math.max(2, Math.round(L / (larg * 2.6)));
        const nx = -(by - ay) / L, ny = (bx - ax) / L;
        for (let i = 0; i < n; i++) { const u = i / n, j = i === 0 ? 0 : (rnd(li * 97 + k * 13 + i) - 0.5) * larg * 1.0; nova.push([ax + (bx - ax) * u + nx * j, ay + (by - ay) * u + ny * j]); }
      }
      nova.push(l[l.length - 1]);
      out.push(nova);
      // galhinhos
      nova.forEach((p, i) => {
        if (i > 0 && i < nova.length - 1 && rnd(li * 31 + i) > 0.9) {
          const a = rnd(i + li) * Math.PI * 2, c = larg * (2 + rnd(i * 3) * 3);
          out.push([p, [p[0] + Math.cos(a) * c * 0.5 + (rnd(i) - 0.5) * larg, p[1] + Math.sin(a) * c * 0.5], [p[0] + Math.cos(a) * c, p[1] + Math.sin(a) * c]]);
        }
      });
    });
    _lavas.set(chave, out);
    return out;
  };
  K.lava = (ctx, linhas0, larg = 16, forca = 1, t = 0) => {
    if (forca <= 0) return;
    const linhas = organica(linhas0, larg);
    const tracar = () => { ctx.beginPath(); linhas.forEach((l) => l.forEach((p, k) => (k ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])))); };
    ctx.save(); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    tracar(); ctx.strokeStyle = '#1a0a06'; ctx.lineWidth = larg * 1.7; ctx.stroke();
    ctx.globalCompositeOperation = 'lighter';
    const pulso = 0.85 + 0.15 * Math.sin(t * 5);
    ctx.globalAlpha = forca * pulso;
    ctx.filter = `blur(${larg * 1.4}px)`; tracar(); ctx.strokeStyle = 'rgba(255,80,15,0.7)'; ctx.lineWidth = larg * 3; ctx.stroke(); ctx.filter = 'none';
    tracar(); ctx.strokeStyle = '#E8540F'; ctx.lineWidth = larg; ctx.stroke();
    tracar(); ctx.strokeStyle = '#FFB347'; ctx.lineWidth = larg * 0.5; ctx.stroke();
    ctx.globalAlpha = forca * pulso * 0.8; tracar(); ctx.strokeStyle = '#FFF0B0'; ctx.lineWidth = larg * 0.18; ctx.stroke();
    ctx.restore();
  };

  // ---------- corrente (elos de ferro alternando de frente e de lado) ----------
  K.corrente = (ctx, x1, y1, x2, y2, flecha = 120, elo = 34, op = {}) => {
    const n = Math.max(2, Math.round(Math.hypot(x2 - x1, y2 - y1) / (elo * 0.82)));
    const pt = (u) => [x1 + (x2 - x1) * u, y1 + (y2 - y1) * u + Math.sin(Math.PI * u) * flecha];
    const cor = op.cor ?? '#6f4b3b', esc = '#1b100c', luz = op.luzCor ?? '#ffb070';
    ctx.save(); ctx.lineCap = 'round';
    for (let i = 0; i < n; i++) {
      const [ax, ay] = pt(i / n), [bx, by] = pt((i + 1) / n);
      const ang = Math.atan2(by - ay, bx - ax), cx = (ax + bx) / 2, cy = (ay + by) / 2;
      ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang);
      if (i % 2 === 0) {
        ctx.lineWidth = elo * 0.42; ctx.strokeStyle = esc; ctx.beginPath(); ctx.ellipse(0, 0, elo * 0.62, elo * 0.36, 0, 0, 7); ctx.stroke();
        ctx.lineWidth = elo * 0.24; ctx.strokeStyle = cor; ctx.stroke();
        ctx.lineWidth = elo * 0.08; ctx.strokeStyle = luz; ctx.globalAlpha = 0.8; ctx.beginPath(); ctx.ellipse(0, 0, elo * 0.62, elo * 0.36, 0, Math.PI * 1.1, Math.PI * 1.7); ctx.stroke(); ctx.globalAlpha = 1;
      } else {
        ctx.fillStyle = esc; ctx.beginPath(); ctx.roundRect(-elo * 0.7, -elo * 0.17, elo * 1.4, elo * 0.34, elo * 0.17); ctx.fill();
        ctx.fillStyle = cor; ctx.beginPath(); ctx.roundRect(-elo * 0.62, -elo * 0.09, elo * 1.24, elo * 0.18, elo * 0.09); ctx.fill();
      }
      ctx.restore();
    }
    ctx.restore();
  };

  // ---------- olho de pedra (como o "abriu o olho" do ref) ----------
  // op: abre 0..1, olhar [x,y] -1..1, cor da íris, luz (ângulo), sem, brilho 0..1
  K.olho = (ctx, x, y, rx, ry, op = {}) => {
    const abre = E.clamp(op.abre ?? 1, 0, 1), luz = op.luz ?? Math.PI * 0.55;
    const [ox, oy] = op.olhar ?? [0, 0];
    ctx.save(); ctx.translate(x, y);
    const caixa = E.elipse(0, 0, rx, ry);
    // fundo da órbita + anéis de profundidade (deslocados pra baixo)
    ctx.fillStyle = '#140b08'; ctx.fill(caixa);
    ctx.save(); ctx.clip(caixa);
    if (abre > 0.02) {
      for (let k = 0; k < 4; k++) { ctx.strokeStyle = k % 2 ? '#2b1a12' : '#3a2416'; ctx.lineWidth = ry * 0.05; ctx.beginPath(); ctx.ellipse(0, ry * 0.05 * k, rx * (0.97 - k * 0.07), ry * (0.95 - k * 0.07), 0, 0, 7); ctx.stroke(); }
      // íris
      const ri = ry * 0.78, ix = ox * rx * 0.32, iy = oy * ry * 0.22 + ry * 0.06;
      const g = ctx.createRadialGradient(ix, iy, ri * 0.05, ix, iy, ri);
      g.addColorStop(0, '#FFF1B8'); g.addColorStop(0.35, op.cor ?? '#FFA733'); g.addColorStop(0.8, '#E0601A'); g.addColorStop(1, '#7A2208');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(ix, iy, ri, 0, 7); ctx.fill();
      ctx.strokeStyle = 'rgba(110,35,8,0.55)'; ctx.lineWidth = Math.max(1.5, ri * 0.025);
      ctx.beginPath(); for (let k = 0; k < 28; k++) { const a = (k / 28) * Math.PI * 2 + rnd(k) * 0.1; ctx.moveTo(ix + Math.cos(a) * ri * 0.38, iy + Math.sin(a) * ri * 0.38); ctx.lineTo(ix + Math.cos(a) * ri * 0.95, iy + Math.sin(a) * ri * 0.95); } ctx.stroke();
      ctx.strokeStyle = '#4a1606'; ctx.lineWidth = ri * 0.07; ctx.beginPath(); ctx.arc(ix, iy, ri * 0.97, 0, 7); ctx.stroke();
      // pupila horizontal arredondada (igual ao ref)
      const pw = ri * (op.pupila ?? 0.95), ph = ri * 0.34;
      ctx.fillStyle = '#1c0a05'; ctx.beginPath(); ctx.roundRect(ix - pw / 2, iy - ph / 2 - ri * 0.08, pw, ph, ph / 2); ctx.fill();
      ctx.strokeStyle = '#ffcf7a'; ctx.globalAlpha = 0.5; ctx.lineWidth = ri * 0.03; ctx.stroke(); ctx.globalAlpha = 1;
      ctx.fillStyle = 'rgba(255,250,230,0.9)'; ctx.beginPath(); ctx.roundRect(ix + ri * 0.18, iy - ri * 0.55, ri * 0.22, ri * 0.16, ri * 0.06); ctx.fill();
      E.brilho(ctx, ix, iy, ri * 1.6, '#FF8A2A', 0.45 * (op.brilho ?? 1));
    }
    // pálpebra de pedra de cima (desce pra fechar) e de baixo
    const yTopo = -ry + (1 - abre) * ry * 1.92;
    const palp = new Path2D(); palp.rect(-rx * 1.1, -ry * 1.2, rx * 2.2, yTopo + ry * 1.2);
    ctx.save(); ctx.clip(palp);
    K.facetas(ctx, caixa, { caixa: [-rx * 1.2, -ry * 1.3, rx * 2.4, ry * 2.6], cel: rx * 0.45, sem: (op.sem ?? 1) + 5, cor: op.corPedra ?? '#6e5d58', luz, contraste: 0.9, contorno: 0, rachas: 0.2 });
    ctx.restore();
    // lábio da pálpebra (borda clara + sombra embaixo)
    ctx.lineCap = 'round';
    ctx.strokeStyle = 'rgba(0,0,0,0.55)'; ctx.lineWidth = ry * 0.14; ctx.beginPath(); ctx.moveTo(-rx, yTopo + ry * 0.07); ctx.lineTo(rx, yTopo + ry * 0.07); ctx.stroke();
    ctx.strokeStyle = '#1b1215'; ctx.lineWidth = ry * 0.08; ctx.beginPath(); ctx.moveTo(-rx, yTopo); ctx.lineTo(rx, yTopo); ctx.stroke();
    ctx.strokeStyle = op.borda ?? '#ffb070'; ctx.globalAlpha = 0.7; ctx.lineWidth = ry * 0.035; ctx.beginPath(); ctx.moveTo(-rx * 0.9, yTopo - ry * 0.05); ctx.lineTo(rx * 0.9, yTopo - ry * 0.05); ctx.stroke(); ctx.globalAlpha = 1;
    ctx.restore();
    // anel de blocos de pedra em volta (com espessura)
    const N = op.blocos ?? 12, esp = ry * 0.32;
    for (let i = 0; i < N; i++) {
      const a0 = (i / N) * Math.PI * 2 + 0.03, a1 = ((i + 1) / N) * Math.PI * 2 - 0.03;
      const pts = [];
      for (let k = 0; k <= 4; k++) { const a = a0 + (a1 - a0) * (k / 4); pts.push([Math.cos(a) * rx * 0.98, Math.sin(a) * ry * 0.98]); }
      for (let k = 4; k >= 0; k--) { const a = a0 + (a1 - a0) * (k / 4); pts.push([Math.cos(a) * (rx + esp * (1 + rnd(i) * 0.3)), Math.sin(a) * (ry + esp * (1 + rnd(i) * 0.3))]); }
      K.bloco(ctx, pts, [0, -esp * 0.28], { cor: op.corBloco ?? '#857069', luz, linha: Math.max(2.5, ry * 0.035), borda: op.borda ?? '#ffb070' });
    }
    ctx.restore();
  };

  // ---------- guardião: cabeça de pedra gigante ----------
  // op: abre (olhos), acorda (lava 0..1), quebra 0..1, olhar [x,y], boca 0..1, bravo 0..1, correntes (bool), luz
  const CABECA = [[-560, 380], [-610, 40], [-575, -290], [-430, -480], [-160, -565], [160, -565], [430, -480], [575, -290], [610, 40], [560, 380], [390, 520], [0, 560], [-390, 520]];
  const PEDACOS = [ // recortes da cabeça para desmoronar
    [[-700, -700], [-120, -700], [-60, -150], [-700, -60]],
    [[-120, -700], [180, -700], [140, -120], [-60, -150]],
    [[180, -700], [700, -700], [700, -40], [140, -120]],
    [[-700, -60], [-60, -150], [-20, 260], [-700, 330]],
    [[-60, -150], [140, -120], [120, 280], [-20, 260]],
    [[140, -120], [700, -40], [700, 340], [120, 280]],
    [[-700, 330], [-20, 260], [120, 280], [700, 340], [700, 700], [-700, 700]],
  ];
  function cabeca(ctx, t, op) {
    const luz = op.luz ?? Math.PI * 0.5; // luz vindo de baixo (lava)
    const abre = op.abre ?? 1, ac = op.acorda ?? 0, bravo = op.bravo ?? 0.6, boca = op.boca ?? 0;
    const silh = new Path2D(); CABECA.forEach((p, i) => (i ? silh.lineTo(p[0], p[1]) : silh.moveTo(p[0], p[1]))); silh.closePath();
    // sombra projetada atrás
    ctx.save(); ctx.translate(26, 34); ctx.fillStyle = 'rgba(10,4,6,0.55)'; ctx.fill(silh); ctx.restore();
    // mandíbula (desce quando abre a boca)
    ctx.save(); ctx.translate(0, boca * 70);
    const mand = new Path2D('M-470,350 L-320,315 L-140,300 L0,312 L140,300 L320,315 L470,350 L540,390 L380,525 L0,565 L-380,525 L-540,390 Z');
    K.facetas(ctx, mand, { caixa: [-620, 260, 1240, 340], cel: 120, sem: 41, cor: '#5a4a47', luz, contorno: 9, borda: '#ff9a4a', bordaLargura: 16, bordaForca: 0.55 });
    ctx.restore();
    // boca acesa por dentro
    if (boca > 0.02) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; E.brilho(ctx, 0, 330 + boca * 30, 360, '#FF6A1A', 0.9 * boca); ctx.restore(); }
    // crânio
    const cran = new Path2D('M-470,350 L-320,315 L-140,300 L0,312 L140,300 L320,315 L470,350 L610,40 L575,-290 L430,-480 L160,-565 L-160,-565 L-430,-480 L-575,-290 L-610,40 Z');
    K.facetas(ctx, cran, { caixa: [-660, -620, 1320, 980], cel: 125, sem: 17, cor: '#5f504c', luz, contraste: 1.1, contorno: 10, borda: '#ff9a4a', bordaLargura: 18, bordaForca: 0.5 });
    // olhos
    for (const lado of [-1, 1]) {
      K.olho(ctx, lado * 275, -40, 150, 100, { abre, olhar: op.olhar ?? [0, 0], luz, sem: lado + 3, brilho: 0.5 + ac * 0.5 });
    }
    // sobrancelhas: blocos grossos inclinados (bravo = pontas internas descem)
    for (const lado of [-1, 1]) {
      const bi = 40 * bravo;
      const pts = [[lado * 80, -170 + bi], [lado * 200, -230 + bi * 0.4], [lado * 360, -262 - bi * 0.1], [lado * 480, -250 - bi * 0.3], [lado * 520, -185 - bi * 0.3], [lado * 380, -168], [lado * 230, -140 + bi * 0.5], [lado * 105, -96 + bi]];
      K.bloco(ctx, lado > 0 ? pts : pts.slice().reverse(), [0, -34], { cor: '#6c5b56', luz, linha: 7, facetada: true, cel: 70, sem: 9 + lado, borda: '#ff9a4a' });
    }
    // nariz
    K.bloco(ctx, [[-55, -110], [55, -110], [95, 170], [-95, 170]], [0, -18], { cor: '#665550', luz, linha: 7, facetada: true, cel: 60, sem: 13, borda: '#ff9a4a' });
    // rachaduras de lava
    K.lava(ctx, [
      [[-120, -560], [-90, -430], [-140, -330], [-100, -230]],
      [[260, -545], [230, -420], [300, -330], [280, -200]],
      [[-610, 60], [-480, 120], [-430, 240], [-470, 350]],
      [[600, 20], [500, 150], [470, 350]],
      [[-470, 350], [-320, 315], [-140, 300], [0, 312], [140, 300], [320, 315], [470, 350]],
    ], 13, ac, t);
    if (op.correntes !== false) {
      K.corrente(ctx, -650, 120, 650, 60, 230, 40);
    }
  }
  K.guardiao = (ctx, t, x, y, s = 1, op = {}) => {
    const q = op.quebra ?? 0;
    ctx.save(); ctx.translate(x, y + (op.ergue ?? 0) * -60); ctx.scale(s, s);
    if (q <= 0) { cabeca(ctx, t, op); ctx.restore(); return; }
    // desmoronando: cada pedaço cai e gira com o crânio inteiro recortado
    PEDACOS.forEach((pl, i) => {
      const cx = pl.reduce((a, p) => a + p[0], 0) / pl.length, cy = pl.reduce((a, p) => a + p[1], 0) / pl.length;
      const atraso = rnd(i + 2) * 0.25, u = E.clamp((q - atraso) / (1 - atraso), 0, 1), k = E.entrada(u);
      ctx.save();
      ctx.translate(cx * k * 0.35, k * k * 1500 * (0.6 + rnd(i) * 0.5) + u * 30);
      ctx.translate(cx, cy); ctx.rotate(k * (rnd(i + 5) - 0.5) * 1.8); ctx.translate(-cx, -cy);
      const p = new Path2D(); pl.forEach((pt, j) => (j ? p.lineTo(pt[0], pt[1]) : p.moveTo(pt[0], pt[1]))); p.closePath();
      ctx.clip(p);
      cabeca(ctx, t, { ...op, acorda: (op.acorda ?? 1) * (1 - u), correntes: false });
      ctx.restore();
    });
    ctx.restore();
  };

  // ---------- caverna de lava em camadas ----------
  // op: yH (horizonte do chão), cor do tema, cascatas [[x, largura]], pilares [[x, largura]], estalactites
  K.caverna = (ctx, t, op = {}) => {
    const yH = op.yH ?? 1180;
    // fundo: degradê quente
    const g = ctx.createLinearGradient(0, -600, 0, yH);
    g.addColorStop(0, '#1a0d0c'); g.addColorStop(0.6, '#3a1b12'); g.addColorStop(1, '#6a2a12');
    ctx.fillStyle = g; ctx.fillRect(-800, -1200, 2680, yH + 1200);
    // parede de fundo facetada (escura, longe)
    const parede = new Path2D(); parede.rect(-800, -1200, 2680, yH + 1210);
    K.facetas(ctx, parede, { caixa: [-800, -1200, 2680, yH + 1220], cel: 170, sem: 71, cor: '#2a1916', claro: '#8a4128', escuro: '#0b0605', luz: Math.PI * 0.5, contraste: 0.6, contorno: 0, linha: 2, pintas: false, rachas: 0.05 });
    // cascatas de lava com riscos descendo
    for (const [cx, w] of op.cascatas ?? [[-60, 110], [1140, 120]]) {
      const lg = ctx.createLinearGradient(cx - w / 2, 0, cx + w / 2, 0);
      lg.addColorStop(0, '#c2410f'); lg.addColorStop(0.3, '#ff8a22'); lg.addColorStop(0.5, '#ffd36a'); lg.addColorStop(0.7, '#ff8a22'); lg.addColorStop(1, '#c2410f');
      ctx.fillStyle = lg; ctx.fillRect(cx - w / 2, -1200, w, yH + 1240);
      ctx.save(); ctx.globalAlpha = 0.5; ctx.strokeStyle = '#fff0b0'; ctx.lineWidth = 5; ctx.lineCap = 'round';
      for (let k = 0; k < 7; k++) { const xx = cx - w * 0.35 + (k / 6) * w * 0.7, ph = ((t * 900 + rnd(k + cx) * 2000) % 2400) - 1200; ctx.beginPath(); ctx.moveTo(xx, ph); ctx.lineTo(xx, ph + 160 + rnd(k) * 120); ctx.stroke(); }
      ctx.restore();
      E.brilho(ctx, cx, yH - 300, w * 4, '#FF6A1A', 0.45);
      ctx.strokeStyle = '#2a120a'; ctx.lineWidth = 8; ctx.strokeRect(cx - w / 2, -1200, w, yH + 1240);
    }
    // pilares de rocha (meio)
    for (const [cx, w] of op.pilares ?? [[200, 260], [880, 280]]) {
      const p = new Path2D(`M${cx - w * 0.42},${yH + 20} C${cx - w * 0.5},${yH - 500} ${cx - w * 0.36},-300 ${cx - w * 0.5},-1200 L${cx + w * 0.5},-1200 C${cx + w * 0.38},-300 ${cx + w * 0.55},${yH - 500} ${cx + w * 0.44},${yH + 20} Z`);
      K.facetas(ctx, p, { caixa: [cx - w * 0.7, -1220, w * 1.4, yH + 1260], cel: 110, sem: cx | 0, cor: '#5e3a2e', claro: '#f08a44', luz: cx < 540 ? Math.PI * 0.85 : Math.PI * 0.15, contraste: 1, contorno: 8, borda: '#ff8a3a', bordaLargura: 16, bordaForca: 0.5, pintas: false });
    }
    // estalactites no teto
    if (op.estalactites !== false) {
      for (let i = 0; i < 9; i++) {
        const x = -100 + i * 160 + rnd(i) * 60, w = 70 + rnd(i + 1) * 90, h = 200 + rnd(i + 2) * 320, y0 = op.teto ?? -560;
        const p = new Path2D(`M${x - w / 2},${y0 - 300} L${x + w / 2},${y0 - 300} L${x + w * 0.2},${y0 + h * 0.6} L${x},${y0 + h} L${x - w * 0.25},${y0 + h * 0.55} Z`);
        K.facetas(ctx, p, { caixa: [x - w, y0 - 320, w * 2, h + 340], cel: 60, sem: i + 90, cor: '#3a2420', claro: '#d06a35', luz: Math.PI * 0.5, contorno: 6, pintas: false, borda: '#ff8a3a', bordaLargura: 8 });
      }
    }
    // linha de lava no horizonte
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    const hg = ctx.createLinearGradient(0, yH - 160, 0, yH + 40); hg.addColorStop(0, 'rgba(255,110,30,0)'); hg.addColorStop(1, 'rgba(255,120,40,0.55)');
    ctx.fillStyle = hg; ctx.fillRect(-800, yH - 160, 2680, 200); ctx.restore();
    K.chao(ctx, t, yH, op.yB ?? 2600, op.fx ?? 540);
  };

  // chão de lajes irregulares em perspectiva
  K.chao = (ctx, t, yH, yB, fx = 540) => {
    const proj = (u, v) => { const k = Math.pow(v, 1.7); const esc = 0.35 + 3.2 * k; return [fx + u * esc, yH + (yB - yH) * k]; };
    const NU = 16, NV = 10;
    const P = [];
    for (let j = 0; j <= NV; j++) for (let i = 0; i <= NU; i++) {
      const u = (i - NU / 2) * 230 + (rnd(i * 7 + j * 31) - 0.5) * 150;
      const v = j / NV + (j > 0 && j < NV ? (rnd(i * 3 + j * 11) - 0.5) * 0.07 : 0);
      P.push(proj(u, Math.max(0, v)));
    }
    const id = (i, j) => j * (NU + 1) + i;
    ctx.save();
    const fundo = ctx.createLinearGradient(0, yH, 0, yB); fundo.addColorStop(0, '#9a5a3a'); fundo.addColorStop(0.35, '#6a4034'); fundo.addColorStop(1, '#3a2522');
    ctx.fillStyle = fundo; ctx.fillRect(-1200, yH, 3480, yB - yH + 400);
    ctx.lineJoin = 'round';
    for (let j = 0; j < NV; j++) for (let i = 0; i < NU; i++) {
      const q = [P[id(i, j)], P[id(i + 1, j)], P[id(i + 1, j + 1)], P[id(i, j + 1)]];
      const r = rnd(i * 13 + j * 7);
      const vj = j / NV;
      const c = mix3(mix3([168, 104, 70], [70, 44, 40], Math.pow(vj, 0.7)), [40, 25, 25], r * 0.25);
      ctx.beginPath(); q.forEach((p, k) => (k ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]))); ctx.closePath();
      ctx.fillStyle = css(c); ctx.fill();
      ctx.strokeStyle = '#21140f'; ctx.lineWidth = 2 + vj * 6; ctx.stroke();
      // trinca ocasional
      if (r > 0.72) { ctx.lineWidth = 1.5 + vj * 3; ctx.beginPath(); ctx.moveTo((q[0][0] + q[1][0]) / 2, (q[0][1] + q[1][1]) / 2); ctx.lineTo((q[0][0] + q[2][0]) / 2 + 10, (q[0][1] + q[2][1]) / 2); ctx.lineTo((q[2][0] + q[3][0]) / 2, (q[2][1] + q[3][1]) / 2); ctx.stroke(); }
      // pedrinhas
      if (r < 0.35) {
        const px = (q[0][0] + q[2][0]) / 2 + (r - 0.2) * 80, py = (q[0][1] + q[2][1]) / 2, rr = 3 + vj * 12;
        ctx.fillStyle = '#2a1a15'; ctx.beginPath(); ctx.ellipse(px, py + rr * 0.3, rr * 1.1, rr * 0.6, 0, 0, 7); ctx.fill();
        ctx.fillStyle = css(mix3(c, [230, 160, 110], 0.35)); ctx.beginPath(); ctx.ellipse(px, py, rr, rr * 0.55, 0, 0, 7); ctx.fill();
      }
    }
    ctx.restore();
  };

  window.Pedra = K;
})();
