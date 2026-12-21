// Elenco: personagens secundários 2D (torcida, adversários, figurantes).
// Estilo dos vídeos de referência: cabeça grande e redonda, membros de tubo,
// sombreado PINTADO e suave (parece volume 3D), contorno fino num tom mais
// escuro da própria cor, rosto simples com sobrancelha grossa.
// Unidades: pés em y=0, y negativo pra cima (igual ao Protagonista).

// ---------------- cor ----------------
const hx = (h) => { h = h.replace('#', ''); if (h.length === 3) h = [...h].map((c) => c + c).join(''); const n = parseInt(h, 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; };
const th = (a) => '#' + a.map((v) => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, '0')).join('');
export const mix = (a, b, t) => { const A = hx(a), B = hx(b); return th(A.map((v, i) => v + (B[i] - v) * t)); };
const lum = (c) => { const [r, g, b] = hx(c); return (0.3 * r + 0.59 * g + 0.11 * b) / 255; };
export const escuro = (c, k = 0.5) => mix(c, '#1b1120', k);
export const claro = (c, k = 0.3) => mix(c, '#fff3dc', k);
const sombraDe = (c) => mix(c, lum(c) < 0.25 ? '#05030a' : '#3b2547', lum(c) < 0.25 ? 0.45 : 0.36);
const linhaDe = (c) => mix(c, '#140b18', lum(c) < 0.25 ? 0.6 : 0.62);
export const rng = (s) => () => ((s = (s * 16807 + 11) % 2147483647) / 2147483647);

// luz atual (direção PARA a luz, em coordenadas do desenho)
let LX = -0.72, LY = -0.68, LW = 5;
const escalaAtual = (c) => { const t = c.getTransform(); return Math.hypot(t.a, t.b) || 1; };

// ---------------- peça pintada ----------------
// recheio em sombra -> área iluminada desfocada deslocada pra luz -> brilho de borda -> contorno.
function forma(c, p, cor, o = {}) {
  const d = o.d ?? 24, k = escalaAtual(c);
  c.save();
  if (!o.semLinha) {
    c.lineJoin = 'round'; c.lineCap = 'round';
    c.strokeStyle = o.linha || linhaDe(cor); c.lineWidth = (o.lw ?? LW) * 2; c.stroke(p);
  }
  c.fillStyle = o.sombra || sombraDe(cor); c.fill(p);
  c.save(); c.clip(p);
  // luz principal (borda macia)
  c.filter = `blur(${Math.max(0.5, d * 0.55 * k)}px)`;
  c.translate(LX * d, LY * d);
  c.fillStyle = cor; c.fill(p);
  c.translate(-LX * d, -LY * d);
  // brilho do lado da luz
  if (o.brilho !== 0) {
    const s = d * 0.75;
    const f = new Path2D(); f.addPath(p); f.addPath(p, new DOMMatrix([1, 0, 0, 1, -LX * s, -LY * s]));
    c.filter = `blur(${Math.max(0.5, d * 0.35 * k)}px)`;
    c.globalAlpha = o.brilho ?? 0.32; c.fillStyle = claro(cor, 0.55); c.fill(f, 'evenodd');
    c.globalAlpha = 1;
  }
  c.filter = 'none';
  if (o.extra) o.extra(c);
  c.restore();
  if (o.linhaDepois) { c.strokeStyle = o.linha || linhaDe(cor); c.lineWidth = (o.lw ?? LW) * 2; c.lineJoin = 'round'; c.stroke(p); }
  c.restore();
}

// tubos em cadeia (braço, perna) como um contorno só, orientação consistente pra união nonzero
function capsulas(pts, rs) {
  const p = new Path2D();
  for (let i = 0; i < pts.length - 1; i++) {
    const [ax, ay] = pts[i], [bx, by] = pts[i + 1], ra = rs[i], rb = rs[i + 1] ?? rs[i];
    const t = Math.atan2(by - ay, bx - ax);
    p.moveTo(ax + ra * Math.cos(t - Math.PI / 2), ay + ra * Math.sin(t - Math.PI / 2));
    p.lineTo(bx + rb * Math.cos(t - Math.PI / 2), by + rb * Math.sin(t - Math.PI / 2));
    p.arc(bx, by, rb, t - Math.PI / 2, t + Math.PI / 2, false);
    p.lineTo(ax + ra * Math.cos(t + Math.PI / 2), ay + ra * Math.sin(t + Math.PI / 2));
    p.arc(ax, ay, ra, t + Math.PI / 2, t + Math.PI * 1.5, false);
    p.closePath();
  }
  return p;
}
const elipse = (x, y, rx, ry, r = 0) => { const p = new Path2D(); p.ellipse(x, y, rx, ry, r, 0, Math.PI * 2); return p; };
const traco = (c, cor, lw, f) => { c.save(); c.strokeStyle = cor; c.lineWidth = lw; c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath(); f(c); c.stroke(); c.restore(); };

// ---------------- tipos de corpo ----------------
const CORPOS = {
  magro: { ombro: 0.125, cintura: 0.085, quadril: 0.095, braco: 0.03, ante: 0.026, perna: 0.044, mao: 0.04 },
  medio: { ombro: 0.145, cintura: 0.1, quadril: 0.105, braco: 0.035, ante: 0.031, perna: 0.05, mao: 0.043 },
  forte: { ombro: 0.2, cintura: 0.125, quadril: 0.12, braco: 0.056, ante: 0.048, perna: 0.062, mao: 0.056 },
  gordo: { ombro: 0.16, cintura: 0.175, quadril: 0.155, braco: 0.045, ante: 0.039, perna: 0.064, mao: 0.05 },
};

// ---------------- expressões ----------------
// sob: [ângulo da sobrancelha (+ = bravo, ponta de dentro desce), altura], olho, boca
export const EXPR = {
  serio: { sob: [0.08, 0], olho: 'normal', boca: 'linha' },
  sorri: { sob: [-0.12, -0.02], olho: 'normal', boca: 'sorriso' },
  ri: { sob: [-0.18, -0.06], olho: 'feliz', boca: 'riso' },
  torce: { sob: [0.22, 0.02], olho: 'normal', boca: 'grito' },
  grita: { sob: [0.4, 0.06], olho: 'bravo', boca: 'grito' },
  bravo: { sob: [0.42, 0.06], olho: 'bravo', boca: 'dentes' },
  convencido: { sob: [0.15, 0], olho: 'meio', boca: 'torto' },
  surpreso: { sob: [-0.3, -0.12], olho: 'arregalado', boca: 'o' },
  dor: { sob: [-0.45, 0.02], olho: 'fechado', boca: 'dor' },
  assustado: { sob: [-0.38, -0.1], olho: 'arregalado', boca: 'dentes' },
  tonto: { sob: [-0.2, -0.04], olho: 'tonto', boca: 'o' },
};

// ---------------- poses de braço (ombro a1, cotovelo a2; a1 0 = pra baixo, + = pra fora) ----------------
export const POSES = {
  solto: [[0.12, 0.08], [0.12, 0.08]],
  torce: [[2.55, 0.35], [2.55, 0.35]],
  punho: [[2.75, 0.45], [0.15, 0.1]],
  aplaude: [[0.45, -1.95], [0.45, -1.95]],
  cintura: [[0.6, -1.7], [0.6, -1.7]],
  guarda: [[0.3, -2.55], [0.42, -2.35]],
  soco: [[1.52, 0.02], [0.32, -2.5]],
  gancho: [[0.9, -1.2], [0.32, -2.5]],
  cruzado: [[0.35, -2.2], [0.35, -2.2]],
  aponta: [[1.25, 0.1], [0.12, 0.08]],
  cabeca: [[2.3, 2.2], [2.3, 2.2]],
  voando: [[2.1, 0.6], [1.7, 0.9]],
};
export const MAOS = { solto: ['aberta', 'aberta'], torce: ['punho', 'punho'], punho: ['punho', 'aberta'], aplaude: ['aberta', 'aberta'], cintura: ['punho', 'punho'], guarda: ['punho', 'punho'], soco: ['punho', 'punho'], gancho: ['punho', 'punho'], cruzado: ['punho', 'punho'], aponta: ['aponta', 'aberta'], cabeca: ['aberta', 'aberta'], voando: ['aberta', 'aberta'] };

// ======================================================================
// desenhar(c, cfg)
// cfg: { altura, corpo, pele, cabelo:{estilo,cor}, barba:{estilo,cor}, roupa:{tipo,cor,padrao,cor2}, calca:{cor}, sapato,
//        cinto, acess:[...], expr, bracos (nome ou [[a1,a2],[a1,a2]]), maos, pernas:{abre,dobra}, inclina, vira (-1..1),
//        olhar:[x,y], boca (0..1 extra abertura), luz:[x,y], sem (semente), cabInc }
// ======================================================================
export function desenhar(c, cfg) {
  const H = cfg.altura ?? 1100, B = CORPOS[cfg.corpo ?? 'medio'];
  const R = H * (cfg.cabeca ?? 0.138);
  LW = cfg.lw ?? Math.max(3, H * 0.0042);
  if (cfg.luz) { const n = Math.hypot(cfg.luz[0], cfg.luz[1]) || 1; LX = cfg.luz[0] / n; LY = cfg.luz[1] / n; } else { LX = -0.72; LY = -0.68; }
  const pele = cfg.pele ?? '#d9a27a';
  const vira = cfg.vira ?? 0;
  const per = cfg.pernas ?? {};
  const desce = (per.dobra ?? 0) * H * 0.07;
  const yQ = -H * 0.46 + desce, yC = -H * 0.56 + desce, yO = -H * 0.705 + desce;
  const hcY = -H + R * 1.08 + desce, hcX = vira * R * 0.08;

  c.save();
  // ---------- cabelo de trás ----------
  const corpoSup = () => { c.translate(0, yQ); c.rotate(cfg.inclina ?? 0); c.translate(0, -yQ); };

  // ---------- pernas ----------
  const abre = per.abre ?? 0.15, dob = per.dobra ?? 0;
  const calca = cfg.calca?.cor ?? '#4a5670';
  const sapato = cfg.sapato ?? '#3a2a22';
  const pernas = [];
  for (const s of [-1, 1]) {
    const qx = s * B.quadril * H * 0.52, px = s * (B.quadril * H * 0.55 + abre * H * 0.13) + (per.passo ?? 0) * s * H * 0.02;
    const ky = (yQ - H * 0.03 + -H * 0.04) / 2 + H * 0.02, kx = (qx + px) / 2 + s * dob * H * 0.075;
    pernas.push({ s, pts: [[qx, yQ - H * 0.01], [kx, ky], [px, -H * 0.075]] });
  }
  const rp = B.perna * H;
  const rpz = [rp * 1.12, rp * 1.02, rp * (cfg.calca?.larga ? 1.15 : 0.92)];
  const pernasP = new Path2D();
  for (const pe of pernas) pernasP.addPath(capsulas(pe.pts, rpz));
  // quadril (liga as pernas)
  const quad = new Path2D();
  quad.moveTo(-B.quadril * H, yQ - H * 0.05); quad.lineTo(B.quadril * H, yQ - H * 0.05);
  quad.lineTo(B.quadril * H * 0.95, yQ + H * 0.04); quad.quadraticCurveTo(0, yQ + H * 0.09, -B.quadril * H * 0.95, yQ + H * 0.04); quad.closePath();
  pernasP.addPath(quad);
  forma(c, pernasP, calca, {
    d: rp * 0.55, extra: (k) => {
      // dobras do tecido
      k.strokeStyle = escuro(calca, 0.35); k.globalAlpha = 0.6; k.lineWidth = LW * 1.1; k.lineCap = 'round';
      for (const pe of pernas) {
        const [, [kx, ky], [fx, fy]] = pe.pts;
        for (const t of [0.3, 0.72, 0.88]) {
          const x = kx + (fx - kx) * t, y = ky + (fy - ky) * t;
          k.beginPath(); k.moveTo(x - rp * 0.5, y - rp * 0.15); k.quadraticCurveTo(x, y + rp * 0.18, x + rp * 0.45, y - rp * 0.22); k.stroke();
        }
        k.beginPath(); k.moveTo(kx - pe.s * rp * 0.4, ky - rp * 0.5); k.quadraticCurveTo(kx, ky - rp * 0.1, kx + pe.s * rp * 0.5, ky - rp * 0.4); k.stroke();
      }
      k.globalAlpha = 1;
      // costura central / remendo
      if (cfg.calca?.remendo) {
        const [, [kx, ky]] = pernas[1].pts;
        const pr = new Path2D(); pr.rect(kx - rp * 0.45, ky - rp * 0.35, rp * 0.9, rp * 0.75);
        k.fillStyle = cfg.calca.remendo; k.fill(pr);
        k.setLineDash([LW * 1.2, LW * 1.2]); k.strokeStyle = claro(cfg.calca.remendo, 0.4); k.lineWidth = LW * 0.8; k.stroke(pr); k.setLineDash([]);
      }
    },
  });

  for (const pe of pernas) {
    // sapato
    const [fx, fy] = pe.pts[2];
    const sp = new Path2D(), toe = pe.s * rp * 0.55;
    sp.moveTo(fx - rp * 0.95 + toe * 0.2, 0);
    sp.lineTo(fx - rp * 0.92 + toe * 0.2, -rp * 0.55);
    sp.quadraticCurveTo(fx + toe * 0.2, -rp * 1.1, fx + rp * 0.75 + toe * 0.4, -rp * 0.55);
    sp.quadraticCurveTo(fx + rp * 1.05 + toe, -rp * 0.5, fx + rp * 1.1 + toe, -rp * 0.12);
    sp.lineTo(fx + rp * 1.05 + toe, 0); sp.closePath();
    forma(c, sp, sapato, { d: rp * 0.3 });
    traco(c, escuro(sapato, 0.45), LW * 1.4, (k) => { k.moveTo(fx - rp * 0.9 + toe * 0.2, -rp * 0.12); k.lineTo(fx + rp * 1.05 + toe, -rp * 0.12); });
  }

  // ---------- corpo de cima ----------
  c.save(); corpoSup();
  const oW = B.ombro * H, cW = B.cintura * H, qW = B.quadril * H * 1.02;
  const roupa = cfg.roupa ?? { tipo: 'camiseta', cor: '#7a4b3a' };
  const rc = roupa.cor;
  const barriga = cfg.corpo === 'gordo' ? H * 0.04 : 0;
  const longo = roupa.tipo === 'tunica' ? H * 0.12 : roupa.tipo === 'manto' ? H * 0.4 : 0;
  const tronco = (topo = 0) => {
    const p = new Path2D();
    p.moveTo(-oW * 0.55, yO - H * 0.008 + topo);
    p.quadraticCurveTo(-oW * 0.98, yO - H * 0.002, -oW, yO + H * 0.05);
    p.bezierCurveTo(-oW * 0.98, yO + H * 0.1, -cW - barriga, yC - H * 0.02, -cW - barriga * 1.2, yC + H * 0.02);
    p.quadraticCurveTo(-qW - barriga * 0.6, yQ, -qW - longo * 0.25, yQ + H * 0.03 + longo);
    p.quadraticCurveTo(0, yQ + H * 0.055 + longo, qW + longo * 0.25, yQ + H * 0.03 + longo);
    p.quadraticCurveTo(qW + barriga * 0.6, yQ, cW + barriga * 1.2, yC + H * 0.02);
    p.bezierCurveTo(cW + barriga, yC - H * 0.02, oW * 0.98, yO + H * 0.1, oW, yO + H * 0.05);
    p.quadraticCurveTo(oW * 0.98, yO - H * 0.002, oW * 0.55, yO - H * 0.008 + topo);
    p.quadraticCurveTo(0, yO + H * 0.012 + topo, -oW * 0.55, yO - H * 0.008 + topo);
    p.closePath();
    return p;
  };
  const peleTronco = roupa.tipo === 'regata' || roupa.tipo === 'colete' || roupa.tipo === 'nu';
  if (peleTronco) {
    forma(c, tronco(), pele, {
      d: oW * 0.14, extra: (k) => {
        if (roupa.tipo !== 'regata') {
          // peitoral e barriga
          k.strokeStyle = escuro(pele, 0.3); k.globalAlpha = 0.55; k.lineWidth = LW * 1.2; k.lineCap = 'round';
          for (const s of [-1, 1]) { k.beginPath(); k.moveTo(s * oW * 0.08, yO + H * 0.06); k.quadraticCurveTo(s * oW * 0.45, yO + H * 0.1, s * oW * 0.7, yO + H * 0.065); k.stroke(); }
          k.beginPath(); k.moveTo(0, yO + H * 0.1); k.lineTo(0, yC); k.stroke();
          if (cfg.pelos) { k.globalAlpha = 0.5; k.strokeStyle = cfg.pelos; k.lineWidth = LW * 0.8; const r = rng(7); for (let i = 0; i < 40; i++) { const x = (r() - 0.5) * oW * 0.7, y = yO + H * 0.04 + r() * H * 0.08; k.beginPath(); k.moveTo(x, y); k.lineTo(x + (r() - 0.5) * 8, y + 9); k.stroke(); } }
          k.globalAlpha = 1;
        }
      },
    });
  }
  // peça de roupa
  let roupaP = null;
  if (roupa.tipo === 'regata') {
    roupaP = new Path2D();
    roupaP.moveTo(-oW * 0.5, yO - H * 0.002);
    roupaP.quadraticCurveTo(-oW * 0.68, yO + H * 0.07, -oW * 0.9, yO + H * 0.11);
    roupaP.bezierCurveTo(-cW - barriga, yC - H * 0.04, -cW - barriga * 1.2, yC, -cW - barriga * 1.2, yC + H * 0.02);
    roupaP.quadraticCurveTo(-qW - barriga * 0.6, yQ, -qW, yQ + H * 0.03);
    roupaP.lineTo(qW, yQ + H * 0.03);
    roupaP.quadraticCurveTo(qW + barriga * 0.6, yQ, cW + barriga * 1.2, yC + H * 0.02);
    roupaP.bezierCurveTo(cW + barriga * 1.2, yC, cW + barriga, yC - H * 0.04, oW * 0.9, yO + H * 0.11);
    roupaP.quadraticCurveTo(oW * 0.68, yO + H * 0.07, oW * 0.5, yO - H * 0.002);
    roupaP.lineTo(oW * 0.3, yO); roupaP.quadraticCurveTo(0, yO + H * 0.07, -oW * 0.3, yO); roupaP.closePath();
  } else if (roupa.tipo === 'colete') {
    roupaP = new Path2D();
    for (const s of [-1, 1]) {
      roupaP.moveTo(s * oW * 0.42, yO - H * 0.006);
      roupaP.quadraticCurveTo(s * oW * 0.98, yO - H * 0.002, s * oW, yO + H * 0.05);
      roupaP.bezierCurveTo(s * oW * 0.96, yO + H * 0.1, s * (cW + barriga), yC - H * 0.02, s * (cW + barriga * 1.2), yC + H * 0.02);
      roupaP.quadraticCurveTo(s * (qW + barriga * 0.6), yQ, s * qW, yQ + H * 0.035);
      roupaP.lineTo(s * oW * 0.2, yQ + H * 0.02);
      roupaP.quadraticCurveTo(s * oW * 0.16, yO + H * 0.12, s * oW * 0.42, yO - H * 0.006);
      roupaP.closePath();
    }
  } else if (roupa.tipo !== 'nu') {
    roupaP = tronco();
  }
  if (roupaP) {
    forma(c, roupaP, rc, {
      d: oW * 0.16, extra: (k) => {
        const r = rng(cfg.sem ?? 3);
        if (roupa.padrao === 'manchas') {
          k.fillStyle = roupa.cor2 ?? escuro(rc, 0.28); k.globalAlpha = 0.55;
          for (let i = 0; i < 16; i++) { const x = (r() - 0.5) * oW * 2, y = yO + r() * (yQ - yO + longo); k.beginPath(); k.ellipse(x, y, 12 + r() * 28, 10 + r() * 22, r() * 3, 0, 7); k.fill(); }
        } else if (roupa.padrao === 'listras') {
          k.fillStyle = roupa.cor2 ?? claro(rc, 0.3); k.globalAlpha = 0.8;
          for (let y = yO + H * 0.03; y < yQ + longo + H * 0.05; y += H * 0.045) k.fillRect(-oW * 1.5, y, oW * 3, H * 0.018);
        } else if (roupa.padrao === 'xadrez') {
          k.fillStyle = roupa.cor2 ?? escuro(rc, 0.3); k.globalAlpha = 0.35;
          for (let y = yO; y < yQ + longo + H * 0.05; y += H * 0.05) k.fillRect(-oW * 1.5, y, oW * 3, H * 0.02);
          for (let x = -oW * 1.2; x < oW * 1.2; x += H * 0.05) k.fillRect(x, yO - 20, H * 0.02, yQ - yO + longo + 80);
        }
        k.globalAlpha = 1;
        if (roupa.remendo) {
          const x = -oW * 0.35, y = yC - H * 0.05; const pr = new Path2D(); pr.rect(x, y, H * 0.05, H * 0.045);
          k.fillStyle = roupa.remendo; k.fill(pr); k.setLineDash([LW, LW]); k.strokeStyle = claro(roupa.remendo, 0.5); k.lineWidth = LW * 0.7; k.stroke(pr); k.setLineDash([]);
        }
        // dobras
        k.strokeStyle = escuro(rc, 0.4); k.globalAlpha = 0.5; k.lineWidth = LW * 1.1; k.lineCap = 'round';
        for (const s of [-1, 1]) {
          k.beginPath(); k.moveTo(s * oW * 0.78, yO + H * 0.09); k.quadraticCurveTo(s * oW * 0.55, yO + H * 0.12, s * oW * 0.48, yO + H * 0.15); k.stroke();
          k.beginPath(); k.moveTo(s * cW * 0.9, yC + H * 0.005); k.quadraticCurveTo(s * cW * 0.5, yC + H * 0.02, s * cW * 0.25, yC + H * 0.005); k.stroke();
        }
        k.globalAlpha = 1;
      },
    });
    // gola / borda
    if (roupa.tipo === 'camiseta' || roupa.tipo === 'tunica' || roupa.tipo === 'manto') {
      const g = new Path2D(); g.moveTo(-oW * 0.32, yO - H * 0.001); g.quadraticCurveTo(0, yO + H * (roupa.tipo === 'tunica' ? 0.07 : 0.035), oW * 0.32, yO - H * 0.001);
      g.quadraticCurveTo(0, yO + H * 0.012, -oW * 0.32, yO - H * 0.001);
      forma(c, g, pele, { d: 4, brilho: 0 });
      traco(c, escuro(rc, 0.3), LW * 1.6, (k) => { k.moveTo(-oW * 0.33, yO); k.quadraticCurveTo(0, yO + H * (roupa.tipo === 'tunica' ? 0.072 : 0.037), oW * 0.33, yO); });
      if (roupa.tipo === 'tunica') traco(c, escuro(rc, 0.45), LW, (k) => { for (let i = 0; i < 3; i++) { const y = yO + H * (0.03 + i * 0.012); k.moveTo(-H * 0.012, y); k.lineTo(H * 0.012, y + H * 0.006); } });
    }
  }
  // cinto
  if (cfg.cinto !== false && roupa.tipo !== 'manto') {
    const cc = cfg.cinto ?? '#3b2a20', yB = roupa.tipo === 'tunica' ? yQ - H * 0.01 : yQ - H * 0.015;
    const wB = (roupa.tipo === 'tunica' ? qW * 1.02 : qW) + barriga * 0.5;
    const cp = new Path2D(); cp.moveTo(-wB, yB - H * 0.016); cp.quadraticCurveTo(0, yB + H * 0.006, wB, yB - H * 0.016); cp.lineTo(wB, yB + H * 0.014); cp.quadraticCurveTo(0, yB + H * 0.036, -wB, yB + H * 0.014); cp.closePath();
    forma(c, cp, cc, { d: 5 });
    const fv = new Path2D(); fv.rect(-H * 0.022 + vira * 8, yB - H * 0.012, H * 0.044, H * 0.036);
    forma(c, fv, cfg.fivela ?? '#b9a27a', { d: 4, lw: LW * 0.8 });
    traco(c, escuro(cfg.fivela ?? '#b9a27a', 0.5), LW, (k) => { k.rect(-H * 0.011 + vira * 8, yB - H * 0.002, H * 0.022, H * 0.016); });
    if (cfg.acess?.includes('bolsinha')) { const b = new Path2D(); b.roundRect(qW * 0.55, yB, H * 0.05, H * 0.055, 6); forma(c, b, '#6b4a30', { d: 6 }); }
  }

  if (cfg.acess?.includes('ombreira')) {
    const x0 = -oW * 0.75, y0 = yO + H * 0.01, x1 = qW * 0.9, y1 = yQ - H * 0.03, w = H * 0.018;
    const t = new Path2D(); t.moveTo(x0 - w * 0.4, y0 - w); t.lineTo(x1 + w * 0.6, y1 - w); t.lineTo(x1 - w * 0.6, y1 + w); t.lineTo(x0 - w * 1.4, y0 + w * 0.6); t.closePath();
    forma(c, t, '#4a3022', { d: 4, extra: (k) => { k.strokeStyle = '#2a1a12'; k.lineWidth = LW; k.setLineDash([LW * 1.3, LW * 1.3]); k.beginPath(); k.moveTo(x0 - w * 0.9, y0 - w * 0.2); k.lineTo(x1, y1); k.stroke(); k.setLineDash([]); } });
  }
  // ---------- braços ----------
  let bp = cfg.bracos ?? 'solto';
  const maos = cfg.maos ?? (typeof bp === 'string' ? MAOS[bp] : null) ?? ['aberta', 'aberta'];
  if (typeof bp === 'string') bp = POSES[bp] ?? POSES.solto;
  const rb = B.braco * H, ra = B.ante * H, rm = B.mao * H;
  const L1 = H * 0.19, L2 = H * 0.17;
  const bracoDe = (i) => {
    const s = i === 0 ? -1 : 1, [a1, a2] = bp[i];
    const ox = s * (oW - rb * 0.8), oy = yO + rb * 0.9;
    const ex = ox + s * Math.sin(a1) * L1, ey = oy + Math.cos(a1) * L1;
    const a = a1 + a2;
    const mx = ex + s * Math.sin(a) * L2, my = ey + Math.cos(a) * L2;
    return { s, o: [ox, oy], e: [ex, ey], m: [mx, my], ang: a };
  };
  const bracos = [bracoDe(0), bracoDe(1)];
  const manga = roupa.tipo === 'camiseta' || roupa.tipo === 'tunica' ? 'curta' : roupa.tipo === 'manto' ? 'longa' : null;
  for (const b of bracos) {
    const i = b.s < 0 ? 0 : 1;
    const corA = manga === 'longa' ? rc : pele;
    forma(c, capsulas([b.o, b.e, b.m], [rb, ra * 1.05, ra * 0.85]), corA, {
      d: rb * 0.55, extra: (k) => {
        if (corA === pele && cfg.corpo === 'forte') {
          // músculo do braço
          k.strokeStyle = escuro(pele, 0.28); k.globalAlpha = 0.55; k.lineWidth = LW * 1.1; k.lineCap = 'round';
          const [ox, oy] = b.o, [ex, ey] = b.e;
          k.beginPath(); k.moveTo(ox + (ex - ox) * 0.25 + b.s * rb * 0.2, oy + (ey - oy) * 0.25); k.quadraticCurveTo(ox + (ex - ox) * 0.55 - b.s * rb * 0.35, oy + (ey - oy) * 0.55, ox + (ex - ox) * 0.85, oy + (ey - oy) * 0.85); k.stroke();
          k.globalAlpha = 1;
        }
      },
    });
    if (manga === 'curta') {
      const t = 0.55, mx = b.o[0] + (b.e[0] - b.o[0]) * t, my = b.o[1] + (b.e[1] - b.o[1]) * t;
      const mg = capsulas([[b.o[0] - b.s * rb * 0.1, b.o[1] - rb * 0.1], [mx, my]], [rb * 1.16, rb * 1.12]);
      forma(c, mg, rc, { d: rb * 0.5 });
    }
    // bracelete de couro / faixas
    const [ex, ey] = b.e, [mx, my] = b.m;
    const em = (t) => [ex + (mx - ex) * t, ey + (my - ey) * t];
    if (cfg.acess?.includes('bracelete')) {
      const [x1, y1] = em(0.4), [x2, y2] = em(0.86);
      forma(c, capsulas([[x1, y1], [x2, y2]], [ra * 1.22, ra * 1.12]), '#4a3022', {
        d: ra * 0.4, extra: (k) => { k.strokeStyle = '#2a1a12'; k.lineWidth = LW * 1.2; k.setLineDash([LW * 1.4, LW * 1.4]); k.beginPath(); k.moveTo(x1, y1); k.lineTo(x2, y2); k.stroke(); k.setLineDash([]); },
      });
      for (const t of [0.52, 0.75]) { const [x, y] = em(t); const f = elipse(x, y, ra * 0.22, ra * 0.22); forma(c, f, '#b8a27a', { d: 2, lw: LW * 0.6, brilho: 0 }); }
    }
    if (cfg.acess?.includes('faixas')) {
      const [x1, y1] = em(0.82), [x2, y2] = em(1.0);
      const fc = cfg.corFaixa ?? '#c4402e';
      forma(c, capsulas([[x1, y1], [x2, y2]], [ra * 1.02, ra * 0.98]), fc, {
        d: ra * 0.35, extra: (k) => {
          k.strokeStyle = escuro(fc, 0.4); k.lineWidth = LW; const n = 4, ang = Math.atan2(y2 - y1, x2 - x1) + Math.PI / 2;
          for (let j = 0; j < n; j++) { const t = (j + 0.5) / n, x = x1 + (x2 - x1) * t, y = y1 + (y2 - y1) * t; k.beginPath(); k.moveTo(x - Math.cos(ang) * ra * 1.2, y - Math.sin(ang) * ra * 1.2 - 4); k.lineTo(x + Math.cos(ang) * ra * 1.2, y + Math.sin(ang) * ra * 1.2 + 4); k.stroke(); }
        },
      });
    }
    // mão
    maoDesenhar(c, b, maos[i] ?? 'aberta', rm, pele, cfg);
    if (cfg.raioX && cfg.raioX.braco === i) raioX(c, b, rb, ra, rm, cfg.raioX);
  }

  // ---------- ombreira ----------
  if (cfg.acess?.includes('ombreira')) {
    const b = bracos[0]; const [ox, oy] = b.o;
    const op = new Path2D(); op.ellipse(ox - rb * 0.1, oy - rb * 0.2, rb * 1.45, rb * 1.1, -0.35, Math.PI * 0.9, Math.PI * 2.1); op.closePath();
    forma(c, op, '#6d7278', { d: rb * 0.45, extra: (k) => { k.fillStyle = '#d2d6da'; for (const t of [-0.5, 0, 0.5]) { k.beginPath(); k.arc(ox + t * rb, oy - rb * 0.55 - Math.abs(t) * -rb * 0.25, LW * 1.3, 0, 7); k.fill(); } } });
  }
  if (cfg.acess?.includes('colar')) traco(c, '#c9b07a', LW * 1.3, (k) => { k.moveTo(-oW * 0.3, yO + H * 0.004); k.quadraticCurveTo(0, yO + H * 0.07, oW * 0.3, yO + H * 0.004); });

  // ---------- cabeça ----------
  c.save();
  c.translate(hcX, hcY); c.rotate(cfg.cabInc ?? 0);
  cabeca(c, cfg, R, pele);
  c.restore();
  c.restore(); // corpoSup
  c.restore();
  return { maos: bracos.map((b) => b.m), cotovelos: bracos.map((b) => b.e), ombros: bracos.map((b) => b.o), cabeca: [hcX, hcY], R, yQ };
}

// ---------------- raio-x (explicação): braço vira diagrama azul-petróleo brilhante com mola no ombro ----------------
function raioX(c, b, rb, ra, rm, rx) {
  const a = rx.t ?? 1, k = escalaAtual(c);
  const [ox, oy] = b.o, [ex, ey] = b.e, [mx, my] = b.m;
  const p = capsulas([b.o, b.e, b.m], [rb * 1.1, ra * 1.12, ra * 0.95]);
  p.addPath(elipse(mx, my, rm * 1.15, rm * 1.15));
  c.save(); c.globalAlpha = a;
  c.fillStyle = '#0b3f49'; c.fill(p);
  c.save(); c.clip(p);
  const xs = [ox, ex, mx], ys = [oy, ey, my];
  const x0 = Math.min(...xs) - rb * 2, x1 = Math.max(...xs) + rb * 2, y0 = Math.min(...ys) - rb * 2, y1 = Math.max(...ys) + rb * 2;
  c.strokeStyle = 'rgba(130,255,240,0.22)'; c.lineWidth = LW * 0.6;
  for (let x = x0; x < x1; x += rb * 0.45) { c.beginPath(); c.moveTo(x, y0); c.lineTo(x, y1); c.stroke(); }
  for (let y = y0; y < y1; y += rb * 0.45) { c.beginPath(); c.moveTo(x0, y); c.lineTo(x1, y); c.stroke(); }
  // músculo (vermelho) ao longo do braço
  const ang1 = Math.atan2(ey - oy, ex - ox), L1 = Math.hypot(ex - ox, ey - oy);
  c.save(); c.translate((ox + ex) / 2 + Math.cos(ang1) * L1 * 0.08, (oy + ey) / 2 + Math.sin(ang1) * L1 * 0.08); c.rotate(ang1);
  const mus = elipse(0, 0, L1 * 0.36, rb * 0.62);
  c.fillStyle = 'rgba(226,84,64,0.85)'; c.fill(mus);
  c.strokeStyle = 'rgba(255,170,150,0.7)'; c.lineWidth = LW * 0.7;
  for (let j = -2; j <= 2; j++) { c.beginPath(); c.moveTo(-L1 * 0.3, j * rb * 0.18); c.quadraticCurveTo(0, j * rb * 0.26, L1 * 0.3, j * rb * 0.18); c.stroke(); }
  c.restore();
  // ossos
  c.strokeStyle = 'rgba(220,250,245,0.9)'; c.lineCap = 'round'; c.lineWidth = ra * 0.32;
  c.beginPath(); c.moveTo(ox, oy); c.lineTo(ex, ey); c.lineTo(mx, my); c.stroke();
  c.fillStyle = '#e8fffb'; for (const [x, y] of [[ex, ey]]) { c.beginPath(); c.arc(x, y, ra * 0.32, 0, 7); c.fill(); }
  c.restore();
  // mola amarela no ombro (fora do clip, brilhando)
  const comp = 1 - 0.45 * (rx.mola ?? 0), Lm = rb * 2.2 * comp, n = 7, amp = rb * 0.75;
  const angM = ang1 + Math.PI; // a mola fica no ombro, empurrando o braço
  c.save(); c.translate(ox, oy); c.rotate(angM + Math.PI);
  c.shadowColor = '#ffd23a'; c.shadowBlur = 26 * k * (0.6 + 0.4 * (rx.brilho ?? 1));
  c.strokeStyle = '#ffd84a'; c.lineWidth = LW * 1.8; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(-rb * 0.6, 0);
  for (let j = 0; j <= n * 2; j++) c.lineTo(-rb * 0.6 + (j / (n * 2)) * Lm, (j % 2 ? 1 : -1) * amp * (j === 0 || j === n * 2 ? 0 : 1));
  c.stroke();
  c.fillStyle = '#fff2a8'; c.beginPath(); c.arc(-rb * 0.6, 0, LW * 2.2, 0, 7); c.fill();
  c.restore();
  // contorno claro brilhante
  c.shadowColor = '#5ffff0'; c.shadowBlur = 22 * k; c.strokeStyle = '#9ffff4'; c.lineWidth = LW * 1.6; c.lineJoin = 'round'; c.stroke(p);
  c.restore();
}

function maoDesenhar(c, b, tipo, rm, pele, cfg) {
  const [mx, my] = b.m, s = b.s;
  c.save();
  c.translate(mx, my);
  c.rotate(-s * b.ang + (s < 0 ? 0 : 0));
  if (tipo === 'punho') {
    const p = new Path2D(); p.roundRect(-rm * 0.95, -rm * 0.55, rm * 1.9, rm * 1.55, rm * 0.55);
    forma(c, p, pele, {
      d: rm * 0.35, extra: (k) => {
        k.strokeStyle = escuro(pele, 0.4); k.lineWidth = LW; k.lineCap = 'round';
        for (let j = -1; j <= 1; j++) { k.beginPath(); k.moveTo(j * rm * 0.5, rm * 0.55); k.lineTo(j * rm * 0.5, rm * 0.95); k.stroke(); }
        k.beginPath(); k.moveTo(-s * rm * 0.9, rm * 0.05); k.quadraticCurveTo(0, rm * 0.35, s * rm * 0.3, rm * 0.25); k.stroke();
      },
    });
  } else {
    const p = new Path2D();
    // palma + dedos juntos (luva) + polegar
    p.roundRect(-rm * 0.72, -rm * 0.4, rm * 1.44, rm * 1.25, rm * 0.5);
    const dd = tipo === 'aponta' ? [[0, 1.45]] : [[-0.42, 1.35], [-0.14, 1.5], [0.14, 1.5], [0.42, 1.35]];
    for (const [x, l] of dd) p.roundRect(x * rm - rm * 0.15, rm * 0.4, rm * 0.3, rm * (l - 0.2), rm * 0.15);
    p.ellipse(s * rm * 0.78, rm * 0.2, rm * 0.22, rm * 0.42, s * 0.6, 0, Math.PI * 2);
    forma(c, p, pele, { d: rm * 0.3 });
  }
  c.restore();
}

// ======================================================================
// cabeça (origem no centro da cabeça)
// ======================================================================
function cabeca(c, cfg, R, pele) {
  const vira = cfg.vira ?? 0, ex = EXPR[cfg.expr ?? 'serio'] ?? EXPR.serio;
  const cab = cfg.cabelo ?? { estilo: 'curto', cor: '#3a2418' };
  const fx = vira * R * 0.32;
  // cabelo de trás
  cabeloTras(c, cab, R);
  // orelhas
  for (const s of [-1, 1]) {
    const ox = s * R * 0.96 + vira * R * 0.12 * (s === Math.sign(vira) ? -1 : 1);
    const o = elipse(ox, R * 0.12, R * 0.17, R * 0.24, s * 0.2);
    forma(c, o, pele, { d: R * 0.06, extra: (k) => { k.strokeStyle = escuro(pele, 0.35); k.lineWidth = LW; k.beginPath(); k.arc(ox + s * R * 0.02, R * 0.12, R * 0.09, -1.5, 1.5 * 1); k.stroke(); } });
    if (s === 1 && cfg.acess?.includes('brinco')) { const b = elipse(ox + R * 0.03, R * 0.38, R * 0.05, R * 0.05); forma(c, b, '#d8b45a', { d: 2, lw: LW * 0.7 }); }
  }
  // rosto: feijão com queixo mais largo
  const f = new Path2D();
  f.moveTo(0, -R * 1.06);
  f.bezierCurveTo(R * 0.62, -R * 1.07, R * 1.02, -R * 0.62, R * 1.0, -R * 0.02);
  f.bezierCurveTo(R * 0.99, R * 0.55, R * 0.78, R * 1.0, 0, R * 1.06);
  f.bezierCurveTo(-R * 0.78, R * 1.0, -R * 0.99, R * 0.55, -R * 1.0, -R * 0.02);
  f.bezierCurveTo(-R * 1.02, -R * 0.62, -R * 0.62, -R * 1.07, 0, -R * 1.06);
  f.closePath();
  forma(c, f, pele, {
    d: R * 0.2, extra: (k) => {
      // bochecha corada e sombra do queixo
      const g = k.createRadialGradient(fx, R * 0.4, R * 0.1, fx, R * 0.4, R * 0.9);
      g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0)');
      k.globalAlpha = 0.12; k.fillStyle = '#d0453c';
      for (const s of [-1, 1]) { k.beginPath(); k.ellipse(fx + s * R * 0.5, R * 0.42, R * 0.18, R * 0.1, 0, 0, 7); k.fill(); }
      k.globalAlpha = 1;
      if (cfg.cicatriz) { k.strokeStyle = mix(pele, '#7a2a2a', 0.45); k.lineWidth = LW * 1.2; k.beginPath(); k.moveTo(fx - R * 0.6, -R * 0.55); k.lineTo(fx - R * 0.25, -R * 0.05); k.stroke(); for (let j = 0; j < 3; j++) { const t = 0.25 + j * 0.25, x = fx - R * 0.6 + R * 0.35 * t, y = -R * 0.55 + R * 0.5 * t; k.beginPath(); k.moveTo(x - R * 0.07, y + R * 0.04); k.lineTo(x + R * 0.07, y - R * 0.04); k.stroke(); } }
      if (cab.estilo === 'careca' || cab.estilo === 'raspado') {
        k.globalAlpha = 0.25; k.fillStyle = '#fff6e8'; k.beginPath(); k.ellipse(-R * 0.35, -R * 0.68, R * 0.28, R * 0.12, -0.5, 0, 7); k.fill(); k.globalAlpha = 1;
        if (cab.estilo === 'raspado') { k.globalAlpha = 0.35; k.fillStyle = cab.cor; const r = rng(5); for (let i = 0; i < 160; i++) { const a = r() * Math.PI, rr = R * (0.6 + r() * 0.45); const x = Math.cos(a + Math.PI) * rr, y = Math.sin(a + Math.PI) * rr * 1.02 - R * 0.05; if (y < -R * 0.35) k.fillRect(x, y, 3, 3); } k.globalAlpha = 1; }
      }
    },
  });
  // barba (antes da boca)
  barba(c, cfg.barba, R, fx, ex);
  // olhos
  const ey = R * 0.08, sep = R * 0.36 * (1 - Math.abs(vira) * 0.18);
  const ol = cfg.olhar ?? [vira * 0.6, 0];
  for (const s of [-1, 1]) olho(c, fx + s * sep, ey, R, ex.olho, s, ol, cfg);
  // sobrancelhas grossas
  const corS = cfg.corSobrancelha ?? escuro(cab.cor ?? '#3a2418', 0.25);
  for (const s of [-1, 1]) {
    const [ang, alt] = ex.sob;
    const x = fx + s * sep, y = ey - R * 0.3 + alt * R;
    c.save(); c.translate(x, y); c.rotate(s * ang);
    const p = new Path2D(); p.moveTo(-R * 0.2, R * 0.02); p.quadraticCurveTo(0, -R * 0.09, R * 0.2, R * 0.0); p.quadraticCurveTo(0, -R * 0.0, -R * 0.2, R * 0.06); p.closePath();
    c.fillStyle = corS; c.strokeStyle = corS; c.lineWidth = R * 0.05; c.lineJoin = 'round'; c.fill(p); c.stroke(p);
    c.restore();
  }
  // nariz
  traco(c, escuro(pele, 0.38), LW * 1.2, (k) => { k.moveTo(fx + R * 0.02 + vira * R * 0.05, ey + R * 0.08); k.quadraticCurveTo(fx + R * 0.12 + vira * R * 0.1, ey + R * 0.3, fx - R * 0.02 + vira * R * 0.1, ey + R * 0.32); });
  c.save(); c.globalAlpha = 0.18; c.fillStyle = '#5a2a20'; c.beginPath(); c.ellipse(fx + vira * R * 0.1, ey + R * 0.36, R * 0.12, R * 0.04, 0, 0, 7); c.fill(); c.restore();
  // boca
  boca(c, ex.boca, fx + vira * R * 0.08, R * 0.6, R, cfg);
  if (cfg.barba?.estilo === 'bigode' || cfg.barba?.estilo === 'cheia') {
    const bc = cfg.barba.cor;
    const p = new Path2D(); const x = fx + vira * R * 0.08, y = R * 0.47;
    p.moveTo(x, y - R * 0.04); p.quadraticCurveTo(x + R * 0.22, y - R * 0.1, x + R * 0.36, y + R * 0.12); p.quadraticCurveTo(x + R * 0.18, y + R * 0.02, x, y + R * 0.06);
    p.quadraticCurveTo(x - R * 0.18, y + R * 0.02, x - R * 0.36, y + R * 0.12); p.quadraticCurveTo(x - R * 0.22, y - R * 0.1, x, y - R * 0.04); p.closePath();
    forma(c, p, bc, { d: R * 0.04, lw: LW * 0.8 });
  }
  // cabelo da frente
  cabeloFrente(c, cab, R, fx, cfg);
  if (cfg.acess?.includes('bandana')) {
    const bc = cfg.corBandana ?? '#b03a2e';
    const p = new Path2D(); p.moveTo(-R * 1.02, -R * 0.38); p.quadraticCurveTo(0, -R * 0.62, R * 1.02, -R * 0.38); p.lineTo(R * 1.0, -R * 0.2); p.quadraticCurveTo(0, -R * 0.44, -R * 1.0, -R * 0.2); p.closePath();
    forma(c, p, bc, { d: R * 0.06 });
    const n = new Path2D(); n.moveTo(R * 0.95, -R * 0.3); n.lineTo(R * 1.35, -R * 0.1); n.lineTo(R * 1.25, R * 0.05); n.lineTo(R * 1.4, R * 0.25); n.lineTo(R * 0.98, -R * 0.15); n.closePath();
    forma(c, n, bc, { d: R * 0.05 });
  }
}

function olho(c, x, y, R, tipo, s, ol, cfg) {
  const lw = LW;
  const escl = '#2a1a1a';
  if (tipo === 'feliz' || tipo === 'fechado') {
    traco(c, escl, lw * 2.1, (k) => { if (tipo === 'feliz') { k.moveTo(x - R * 0.13, y + R * 0.04); k.quadraticCurveTo(x, y - R * 0.12, x + R * 0.13, y + R * 0.04); } else { k.moveTo(x - R * 0.14, y - R * 0.02); k.quadraticCurveTo(x, y + R * 0.07, x + R * 0.14, y - R * 0.02); } });
    return;
  }
  const big = (tipo === 'arregalado' ? 1.25 : 1) * (cfg.olhoTam ?? 1);
  const rx = R * 0.12 * big, ry = R * 0.15 * big;
  c.save();
  const p = elipse(x, y, rx, ry);
  c.fillStyle = '#fbf6ee'; c.fill(p);
  c.save(); c.clip(p);
  // íris escura
  const px = x + (ol[0] ?? 0) * rx * 0.45, py = y + (ol[1] ?? 0) * ry * 0.4 + R * 0.015;
  c.fillStyle = cfg.corOlho ?? '#3b2a22'; c.beginPath(); c.ellipse(px, py, rx * 0.66, ry * 0.7, 0, 0, 7); c.fill();
  c.fillStyle = '#120a0a'; c.beginPath(); c.ellipse(px, py, rx * 0.36, ry * 0.4, 0, 0, 7); c.fill();
  c.fillStyle = '#ffffff'; c.beginPath(); c.arc(px - rx * 0.25, py - ry * 0.3, rx * 0.18, 0, 7); c.fill();
  // pálpebra (bravo / meio)
  if (tipo === 'bravo' || tipo === 'meio') {
    c.fillStyle = cfg.pele ?? '#d9a27a';
    c.beginPath();
    if (tipo === 'bravo') { c.moveTo(x - rx * 1.3, y - ry * (s > 0 ? 0.2 : 1.2)); c.lineTo(x + rx * 1.3, y - ry * (s > 0 ? 1.2 : 0.2)); c.lineTo(x + rx * 1.3, y - ry * 2); c.lineTo(x - rx * 1.3, y - ry * 2); }
    else { c.rect(x - rx * 1.3, y - ry * 2, rx * 2.6, ry * 1.65); }
    c.fill();
  }
  if (tipo === 'tonto') { c.strokeStyle = '#2a1a1a'; c.lineWidth = lw; c.beginPath(); for (let a = 0; a < 12; a += 0.3) { const r = a * rx * 0.07; c.lineTo(x + Math.cos(a) * r, y + Math.sin(a) * r); } c.stroke(); }
  c.restore();
  // contorno: linha de cima grossa
  c.strokeStyle = escl; c.lineCap = 'round';
  c.lineWidth = lw * 0.9; c.stroke(p);
  c.lineWidth = lw * (cfg.olhoTam && cfg.olhoTam < 1 ? 1.3 : 1.8);
  c.beginPath();
  if (tipo === 'bravo') { c.moveTo(x - rx * 1.05, y - ry * (s > 0 ? 0.15 : 0.95)); c.lineTo(x + rx * 1.05, y - ry * (s > 0 ? 0.95 : 0.15)); }
  else if (tipo === 'meio') { c.moveTo(x - rx * 1.05, y - ry * 0.35); c.lineTo(x + rx * 1.05, y - ry * 0.35); }
  else c.ellipse(x, y, rx, ry, 0, Math.PI * 1.1, Math.PI * 1.9);
  c.stroke();
  c.restore();
}

function boca(c, tipo, x, y, R, cfg) {
  const ab = cfg.boca ?? 0;
  const lc = '#3a1418';
  if (tipo === 'linha') { traco(c, lc, LW * 1.4, (k) => { k.moveTo(x - R * 0.14, y); k.quadraticCurveTo(x, y + R * 0.02, x + R * 0.14, y - R * 0.01); }); return; }
  if (tipo === 'sorriso') { traco(c, lc, LW * 1.4, (k) => { k.moveTo(x - R * 0.2, y - R * 0.03); k.quadraticCurveTo(x, y + R * 0.13, x + R * 0.2, y - R * 0.03); }); return; }
  if (tipo === 'torto') { traco(c, lc, LW * 1.4, (k) => { k.moveTo(x - R * 0.15, y + R * 0.02); k.quadraticCurveTo(x + R * 0.05, y + R * 0.04, x + R * 0.18, y - R * 0.06); }); return; }
  const p = new Path2D();
  if (tipo === 'grito') {
    const w = R * (0.26 + ab * 0.05), h = R * (0.36 + ab * 0.12);
    p.moveTo(x - w, y - h * 0.25); p.quadraticCurveTo(x, y - h * 0.42, x + w, y - h * 0.25); p.bezierCurveTo(x + w * 1.05, y + h * 0.5, x + w * 0.4, y + h * 0.72, x, y + h * 0.72); p.bezierCurveTo(x - w * 0.4, y + h * 0.72, x - w * 1.05, y + h * 0.5, x - w, y - h * 0.25); p.closePath();
  } else if (tipo === 'riso') {
    const w = R * 0.28, h = R * 0.26;
    p.moveTo(x - w, y - h * 0.3); p.quadraticCurveTo(x, y - h * 0.1, x + w, y - h * 0.3); p.bezierCurveTo(x + w * 0.9, y + h * 0.6, x - w * 0.9, y + h * 0.6, x - w, y - h * 0.3); p.closePath();
  } else if (tipo === 'o') {
    p.ellipse(x, y + R * 0.04, R * 0.09, R * (0.12 + ab * 0.06), 0, 0, 7);
  } else if (tipo === 'dentes' || tipo === 'dor') {
    const w = R * 0.25, h = R * 0.15;
    if (tipo === 'dor') { p.moveTo(x - w, y + h * 0.4); p.quadraticCurveTo(x - w * 0.5, y - h * 0.6, x, y - h * 0.2); p.quadraticCurveTo(x + w * 0.5, y - h * 0.7, x + w, y + h * 0.3); p.quadraticCurveTo(x, y + h * 0.9, x - w, y + h * 0.4); }
    else { p.moveTo(x - w, y - h * 0.3); p.quadraticCurveTo(x, y - h * 0.7, x + w, y - h * 0.3); p.quadraticCurveTo(x + w * 1.05, y + h * 0.6, x, y + h * 0.75); p.quadraticCurveTo(x - w * 1.05, y + h * 0.6, x - w, y - h * 0.3); }
    p.closePath();
  }
  c.save();
  c.fillStyle = '#4a1218'; c.fill(p);
  c.save(); c.clip(p);
  if (tipo !== 'o') { c.fillStyle = '#f6efe4'; c.fillRect(x - R, y - R * 0.6, R * 2, R * (tipo === 'grito' ? 0.52 : 0.54)); }
  if (tipo === 'dentes' || tipo === 'dor') { c.fillStyle = '#f6efe4'; c.fillRect(x - R, y - R * 0.3, R * 2, R * 0.6); c.strokeStyle = '#c9bfb3'; c.lineWidth = LW * 0.6; c.beginPath(); c.moveTo(x - R, y); c.lineTo(x + R, y); for (let j = -2; j <= 2; j++) { c.moveTo(x + j * R * 0.09, y - R * 0.1); c.lineTo(x + j * R * 0.09, y + R * 0.1); } c.stroke(); }
  if (tipo === 'grito' || tipo === 'riso') { c.fillStyle = '#d0545a'; c.beginPath(); c.ellipse(x, y + R * (tipo === 'grito' ? 0.32 + ab * 0.06 : 0.14), R * 0.17, R * 0.1, 0, 0, 7); c.fill(); }
  c.restore();
  c.strokeStyle = lc; c.lineWidth = LW * 1.3; c.lineJoin = 'round'; c.stroke(p);
  c.restore();
}

function barba(c, b, R, fx, ex) {
  if (!b || b.estilo === 'bigode') return;
  const cor = b.cor;
  if (b.estilo === 'rala') {
    c.save(); c.globalAlpha = 0.35; c.fillStyle = cor; const r = rng(9);
    for (let i = 0; i < 220; i++) { const a = r() * Math.PI, rr = R * (0.6 + r() * 0.42); const x = Math.cos(a) * rr * 0.98, y = Math.sin(a) * rr; if (y > R * 0.22) c.fillRect(x, y, 3, 3); }
    c.restore(); return;
  }
  const p = new Path2D();
  if (b.estilo === 'cheia') {
    p.moveTo(-R * 0.98, R * 0.0);
    p.bezierCurveTo(-R * 0.95, R * 0.55, -R * 0.75, R * 1.2, fx - R * 0.15, R * 1.38);
    p.lineTo(fx, R * 1.5); p.lineTo(fx + R * 0.15, R * 1.38);
    p.bezierCurveTo(R * 0.75, R * 1.2, R * 0.95, R * 0.55, R * 0.98, R * 0.0);
    p.lineTo(R * 0.85, R * 0.05);
    p.bezierCurveTo(R * 0.7, R * 0.5, fx + R * 0.45, R * 0.4, fx, R * 0.42);
    p.bezierCurveTo(fx - R * 0.45, R * 0.4, -R * 0.7, R * 0.5, -R * 0.85, R * 0.05);
    p.closePath();
  } else if (b.estilo === 'cavanhaque') {
    p.moveTo(fx - R * 0.2, R * 0.78); p.quadraticCurveTo(fx, R * 0.72, fx + R * 0.2, R * 0.78); p.quadraticCurveTo(fx + R * 0.15, R * 1.12, fx, R * 1.2); p.quadraticCurveTo(fx - R * 0.15, R * 1.12, fx - R * 0.2, R * 0.78); p.closePath();
  }
  forma(c, p, cor, {
    d: R * 0.12, extra: (k) => {
      k.strokeStyle = claro(cor, 0.25); k.globalAlpha = 0.45; k.lineWidth = LW * 0.9; k.lineCap = 'round';
      const r = rng(4);
      for (let i = 0; i < 14; i++) { const x = (r() - 0.5) * R * 1.4, y = R * (0.6 + r() * 0.7); k.beginPath(); k.moveTo(x, y); k.quadraticCurveTo(x + (r() - 0.5) * 10, y + R * 0.1, x + (r() - 0.5) * 12, y + R * 0.18); k.stroke(); }
      k.globalAlpha = 1;
    },
  });
}

// ---------------- cabelos (prioridade do usuário: cabelo bonito) ----------------
function mechasLinhas(k, cor, R, n, sem, y0 = -R * 0.9, y1 = -R * 0.3) {
  const r = rng(sem);
  k.strokeStyle = escuro(cor, 0.35); k.globalAlpha = 0.55; k.lineWidth = LW * 0.9; k.lineCap = 'round';
  for (let i = 0; i < n; i++) { const x = (r() - 0.5) * R * 1.6; k.beginPath(); k.moveTo(x * 0.6, y0 + r() * R * 0.1); k.quadraticCurveTo(x + (r() - 0.5) * R * 0.3, (y0 + y1) / 2, x * 1.1, y1 + r() * R * 0.2); k.stroke(); }
  // faixa de brilho
  k.globalAlpha = 0.35; k.strokeStyle = claro(cor, 0.6); k.lineWidth = R * 0.07;
  k.beginPath(); k.arc(-R * 0.1, -R * 0.15, R * 0.78, Math.PI * 1.18, Math.PI * 1.5); k.stroke();
  k.lineWidth = R * 0.035; k.beginPath(); k.arc(-R * 0.1, -R * 0.15, R * 0.68, Math.PI * 1.25, Math.PI * 1.45); k.stroke();
  k.globalAlpha = 1;
}
function cabeloTras(c, cab, R) {
  const cor = cab.cor;
  if (cab.estilo === 'longo') {
    const p = new Path2D(); p.moveTo(-R * 1.08, -R * 0.2); p.bezierCurveTo(-R * 1.3, R * 0.6, -R * 1.25, R * 1.3, -R * 0.9, R * 1.55); p.lineTo(R * 0.9, R * 1.55); p.bezierCurveTo(R * 1.25, R * 1.3, R * 1.3, R * 0.6, R * 1.08, -R * 0.2); p.closePath();
    forma(c, p, cor, { d: R * 0.15, extra: (k) => mechasLinhas(k, cor, R, 10, 3, R * 0.2, R * 1.5) });
  } else if (cab.estilo === 'rabo') {
    const p = new Path2D(); p.ellipse(R * 0.95, -R * 0.55, R * 0.3, R * 0.28, 0, 0, 7);
    p.moveTo(R * 1.0, -R * 0.4); p.bezierCurveTo(R * 1.45, R * 0.0, R * 1.3, R * 0.7, R * 1.05, R * 1.0); p.bezierCurveTo(R * 1.15, R * 0.5, R * 1.0, R * 0.1, R * 0.8, -R * 0.35); p.closePath();
    forma(c, p, cor, { d: R * 0.1 });
  } else if (cab.estilo === 'trancas') {
    for (const s of [-1, 1]) { const pts = []; for (let i = 0; i < 6; i++) pts.push([s * R * (0.98 + i * 0.03), R * (0.0 + i * 0.28)]); forma(c, capsulas(pts, pts.map((_, i) => R * (0.16 - i * 0.012))), cor, { d: R * 0.06, extra: (k) => { k.strokeStyle = escuro(cor, 0.4); k.lineWidth = LW; for (const [x, y] of pts) { k.beginPath(); k.moveTo(x - R * 0.13, y - R * 0.05); k.lineTo(x + R * 0.13, y + R * 0.05); k.stroke(); } } }); }
  }
}
function cabeloFrente(c, cab, R, fx, cfg) {
  const cor = cab.cor, e = cab.estilo;
  if (e === 'careca' || e === 'raspado') return;
  const p = new Path2D();
  if (e === 'curto' || e === 'longo' || e === 'rabo' || e === 'trancas') {
    // casco + franja em mechas que caem
    p.moveTo(-R * 1.04, -R * 0.05);
    p.bezierCurveTo(-R * 1.2, -R * 0.9, -R * 0.6, -R * 1.28, R * 0.05, -R * 1.22);
    p.bezierCurveTo(R * 0.75, -R * 1.22, R * 1.2, -R * 0.85, R * 1.05, -R * 0.05);
    // costeleta direita
    p.lineTo(R * 0.92, -R * 0.12); p.quadraticCurveTo(R * 0.9, -R * 0.42, R * 0.78, -R * 0.5);
    // franja (mechas pontudas pra baixo)
    const n = e === 'rabo' ? 0 : 4;
    if (n) {
      const xs = [0.7, 0.36, 0.02, -0.34, -0.7];
      for (let i = 0; i < n; i++) {
        const a = xs[i] * R + fx * 0.4, b = xs[i + 1] * R + fx * 0.4, m = (a + b) / 2;
        p.quadraticCurveTo(a - R * 0.02, -R * 0.45, m + R * 0.03, -R * (0.28 + (i % 2) * 0.08));
        p.quadraticCurveTo(m - R * 0.05, -R * 0.5, b, -R * 0.58);
      }
    } else { p.quadraticCurveTo(0, -R * 0.78, -R * 0.78, -R * 0.5); }
    p.quadraticCurveTo(-R * 0.9, -R * 0.42, -R * 0.92, -R * 0.12);
    p.closePath();
  } else if (e === 'topete') {
    p.moveTo(-R * 1.04, -R * 0.05);
    p.bezierCurveTo(-R * 1.15, -R * 0.95, -R * 0.55, -R * 1.25, R * 0.15, -R * 1.3);
    p.bezierCurveTo(R * 0.6, -R * 1.45, R * 1.25, -R * 1.2, R * 1.12, -R * 0.75);
    p.bezierCurveTo(R * 1.15, -R * 0.4, R * 1.08, -R * 0.2, R * 1.04, -R * 0.05);
    p.lineTo(R * 0.92, -R * 0.15); p.quadraticCurveTo(R * 0.92, -R * 0.55, R * 0.6, -R * 0.62);
    p.bezierCurveTo(R * 0.1, -R * 0.5, -R * 0.3, -R * 0.9, -R * 0.68, -R * 0.55);
    p.quadraticCurveTo(-R * 0.9, -R * 0.4, -R * 0.92, -R * 0.15);
    p.closePath();
  } else if (e === 'cacheado') {
    const r = rng(cfg.sem ?? 2);
    for (let i = 0; i < 17; i++) {
      const a = Math.PI * (1.0 + (i / 16) * 1.0), rr = R * (0.98 + r() * 0.08);
      const x = Math.cos(a) * rr, y = Math.sin(a) * rr * 1.02 - R * 0.08, cr = R * (0.24 + r() * 0.07);
      p.moveTo(x + cr, y); p.arc(x, y, cr, 0, Math.PI * 2, false);
    }
    p.moveTo(-R * 1.02, -R * 0.1); p.bezierCurveTo(-R * 1.15, -R * 0.95, -R * 0.6, -R * 1.25, 0, -R * 1.22); p.bezierCurveTo(R * 0.6, -R * 1.25, R * 1.15, -R * 0.95, R * 1.02, -R * 0.1);
    p.quadraticCurveTo(R * 0.7, -R * 0.7, 0, -R * 0.68); p.quadraticCurveTo(-R * 0.7, -R * 0.7, -R * 1.02, -R * 0.1); p.closePath();
    const q = new Path2D(); q.addPath(p);
    // linha da testa: recorta
    forma(c, q, cor, {
      d: R * 0.12, extra: (k) => {
        const r2 = rng(8); k.strokeStyle = claro(cor, 0.45); k.globalAlpha = 0.5; k.lineWidth = LW;
        for (let i = 0; i < 26; i++) { const a = Math.PI * (1.0 + r2()), rr = R * (0.6 + r2() * 0.5); const x = Math.cos(a) * rr, y = Math.sin(a) * rr - R * 0.1; k.beginPath(); k.arc(x, y, R * 0.07, 3.6, 5.6); k.stroke(); }
        k.globalAlpha = 1;
      },
    });
    // contorno da testa por baixo (testa limpa)
    return;
  } else if (e === 'moicano') {
    for (let i = 0; i < 6; i++) { const a = Math.PI * (1.15 + i * 0.14), x = Math.cos(a) * R * 0.95 * 0.25, y = Math.sin(a) * R * 1.05; p.moveTo(x - R * 0.12, y + R * 0.15); p.lineTo(x * 1.6, y - R * 0.38); p.lineTo(x + R * 0.12, y + R * 0.15); p.closePath(); }
    p.roundRect(-R * 0.18, -R * 1.1, R * 0.36, R * 0.6, R * 0.15);
  } else if (e === 'capuz') {
    p.moveTo(-R * 1.25, R * 0.9); p.bezierCurveTo(-R * 1.45, -R * 0.6, -R * 0.8, -R * 1.45, 0, -R * 1.42); p.bezierCurveTo(R * 0.8, -R * 1.45, R * 1.45, -R * 0.6, R * 1.25, R * 0.9);
    p.lineTo(R * 0.95, R * 0.75); p.bezierCurveTo(R * 1.05, -R * 0.2, R * 0.6, -R * 0.95, 0, -R * 0.95); p.bezierCurveTo(-R * 0.6, -R * 0.95, -R * 1.05, -R * 0.2, -R * 0.95, R * 0.75); p.closePath();
    forma(c, p, cab.cor, { d: R * 0.18, extra: (k) => { k.strokeStyle = escuro(cab.cor, 0.4); k.globalAlpha = 0.5; k.lineWidth = LW * 1.2; k.beginPath(); k.moveTo(-R * 0.2, -R * 1.4); k.quadraticCurveTo(-R * 0.1, -R * 1.2, 0, -R * 0.96); k.stroke(); k.globalAlpha = 1; } });
    return;
  } else if (e === 'chapeu') {
    const ab = new Path2D(); ab.ellipse(0, -R * 0.72, R * 1.55, R * 0.32, 0, 0, 7);
    forma(c, ab, cor, { d: R * 0.1 });
    p.moveTo(-R * 0.85, -R * 0.75); p.bezierCurveTo(-R * 0.9, -R * 1.5, R * 0.9, -R * 1.5, R * 0.85, -R * 0.75); p.quadraticCurveTo(0, -R * 0.62, -R * 0.85, -R * 0.75); p.closePath();
    forma(c, p, cor, { d: R * 0.15, extra: (k) => { k.fillStyle = cfg.corFita ?? '#8a2e26'; k.fillRect(-R, -R * 0.95, R * 2, R * 0.16); } });
    return;
  }
  forma(c, p, cor, { d: R * 0.16, extra: (k) => mechasLinhas(k, cor, R, 9, cfg.sem ?? 1) });
}

// ======================================================================
// gerador de figurantes variados (torcida)
// ======================================================================
const PELES = ['#f1c9a5', '#e0ac85', '#c98d62', '#a86b45', '#7d4b2e', '#5c3622', '#f3d2b8', '#d49a70'];
const CABELOS = ['#2a1a12', '#4a2c1a', '#6e4224', '#a8662e', '#c9a05a', '#e3cf9a', '#1d1a1c', '#7a7672', '#b5472a'];
const ROUPAS = ['#8a3b2e', '#2f6b6b', '#b07a2a', '#5b6b2f', '#6a2f45', '#3b4f7a', '#d9c7a0', '#7a5a3a', '#5a5d63', '#9a5a2a', '#3f6e4a', '#a64a3a'];
const CALCAS = ['#3e4a63', '#5a4a3a', '#4a4440', '#6b5a43', '#2f3a4e', '#59613f'];
export function figurante(sem, extra = {}) {
  const r = rng(sem * 7919 + 13);
  const pick = (a) => a[Math.floor(r() * a.length)];
  const corpo = pick(['magro', 'medio', 'medio', 'forte', 'gordo']);
  const estilos = ['curto', 'curto', 'topete', 'cacheado', 'careca', 'rabo', 'longo', 'raspado', 'moicano', 'capuz', 'chapeu', 'trancas'];
  const cab = { estilo: pick(estilos), cor: pick(CABELOS) };
  if (cab.estilo === 'capuz') cab.cor = pick(ROUPAS);
  if (cab.estilo === 'chapeu') cab.cor = pick(['#5a4430', '#6b5a43', '#3b3330', '#7a5a3a']);
  const tipo = pick(['camiseta', 'camiseta', 'tunica', 'regata', 'colete', 'manto']);
  const rc = pick(ROUPAS);
  const cfg = {
    sem,
    altura: 1000 + r() * 260,
    corpo,
    pele: pick(PELES),
    cabelo: cab,
    barba: r() < 0.35 ? { estilo: pick(['cheia', 'cavanhaque', 'bigode', 'rala']), cor: escuro(cab.cor, 0.1) } : null,
    roupa: { tipo, cor: rc, padrao: pick([null, null, 'listras', 'manchas', 'xadrez']), cor2: pick(ROUPAS), remendo: r() < 0.3 ? pick(ROUPAS) : null },
    calca: { cor: pick(CALCAS), larga: r() < 0.4, remendo: r() < 0.2 ? pick(ROUPAS) : null },
    sapato: pick(['#3a2a22', '#5a3a26', '#2b2626', '#6b4a30']),
    cinto: pick(['#3b2a20', '#5a3a22', '#2a2220']),
    acess: [r() < 0.25 && 'bandana', r() < 0.2 && 'brinco', r() < 0.2 && 'colar', r() < 0.2 && 'bracelete', r() < 0.15 && 'bolsinha'].filter(Boolean),
    cicatriz: r() < 0.1,
    corBandana: pick(['#b03a2e', '#2f5f8a', '#c79a2e', '#3f6e4a']),
    expr: pick(['torce', 'torce', 'grita', 'ri', 'sorri', 'surpreso']),
    bracos: pick(['torce', 'punho', 'aplaude', 'solto', 'torce', 'punho', 'aponta']),
    vira: (r() - 0.5) * 0.8,
    olhar: [(r() - 0.5) * 1.2, (r() - 0.5) * 0.5],
  };
  if (cfg.roupa.tipo === 'colete') cfg.pelos = r() < 0.4 ? escuro(cab.cor, 0.1) : null;
  return Object.assign(cfg, extra);
}

// ======================================================================
// Brutus: o grandalhão da guilda (adversário)
// ======================================================================
export const BRUTUS = {
  sem: 77,
  altura: 1330,
  corpo: 'forte',
  cabeca: 0.12,
  olhoTam: 0.82,
  pele: '#c98a60',
  cabelo: { estilo: 'raspado', cor: '#3a2016' },
  barba: { estilo: 'cheia', cor: '#7a3a1e' },
  corSobrancelha: '#5a2a16',
  roupa: { tipo: 'colete', cor: '#5a3a26' },
  pelos: '#6a3a1e',
  calca: { cor: '#4d5466', larga: true, remendo: '#7a5a3a' },
  sapato: '#2f2420',
  cinto: '#2a1c14',
  fivela: '#b8a070',
  acess: ['bracelete', 'faixas', 'ombreira'],
  corFaixa: '#c4402e',
  cicatriz: true,
  expr: 'convencido',
  bracos: 'guarda',
  pernas: { abre: 0.4, dobra: 0.35 },
};

export const Elenco = { desenhar, figurante, BRUTUS, EXPR, POSES, MAOS, mix, escuro, claro };
export default Elenco;
