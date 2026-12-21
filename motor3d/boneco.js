// Bonecos 3D no modelo dos vídeos de referência novos: cabeça esfera grande com rosto DESENHADO,
// tronco de pano, braços e pernas de tubo, mãos com dedos, contorno fino mais escuro que a cor.
// O personagem fica de frente pro +z. Lado E (esquerdo do boneco) = +x, D = -x.
import { THREE, matPintado, comContorno, escurecer, canvasTex, pintar, tuboAfinado, rnd, clamp } from './base.js';

const V = (x, y, z) => new THREE.Vector3(x, y, z);
const CIMA = V(0, 1, 0);

function malha(geo, mat, op = {}) {
  const m = new THREE.Mesh(geo, mat);
  m.castShadow = op.sombra ?? true; m.receiveShadow = op.recebe ?? true;
  if (op.contorno !== false) comContorno(m, op.corContorno ?? escurecer(mat.color?.getHex?.() ?? 0x888888, 0.45).getStyle(), op.esp ?? 1);
  return m;
}
function junta(nome, pai, x = 0, y = 0, z = 0) { const g = new THREE.Group(); g.name = nome; g.position.set(x, y, z); pai.add(g); return g; }

// ---------------- rostos (texturas desenhadas) ----------------
// cabeça: canvas 2048x1024 equiretangular; frente no x=512, equador y=512; 326 px por radiano
const PXR = 2048 / (Math.PI * 2);
function desenharOlho(x, cx, cy, s, e, cor) {
  const w = (e.olhoW ?? 0.11) * PXR, h = (e.olhoH ?? 0.085) * PXR;
  const arreg = e.arregalado ?? 0;
  const palp = clamp(Math.max(e.palpebra ?? 0.4, e.piscar ?? 0) * (1 - arreg), 0, 1);
  x.save(); x.translate(cx, cy);
  if (palp > 0.93) {
    x.strokeStyle = cor.linha; x.lineWidth = 9; x.lineCap = 'round';
    x.beginPath(); if (e.feliz) x.arc(0, h * 0.5, w * 0.9, Math.PI * 1.15, Math.PI * 1.85); else { x.moveTo(-w, 0); x.quadraticCurveTo(0, h * 0.45, w, 0); }
    x.stroke(); x.restore(); return;
  }
  const ww = w * (1 + arreg * 0.25), hh = h * (1 + arreg * 0.7);
  const forma = new Path2D(); forma.ellipse(0, 0, ww, hh, 0, 0, Math.PI * 2);
  x.fillStyle = '#fff'; x.fill(forma);
  x.save(); x.clip(forma);
  const ix = (e.olharX ?? 0) * ww * 0.45 * s * 0 + (e.olharX ?? 0) * ww * 0.45, iy = (e.olharY ?? 0) * hh * 0.35;
  if (cor.iris) { x.fillStyle = cor.iris; x.beginPath(); x.arc(ix, iy, hh * (arreg ? 0.55 : 0.78), 0, 7); x.fill(); x.strokeStyle = cor.irisLinha; x.lineWidth = 3; x.stroke(); }
  x.fillStyle = cor.pupila; x.beginPath(); x.arc(ix, iy, hh * (cor.iris ? 0.36 : 0.62) * (arreg ? 0.6 : 1), 0, 7); x.fill();
  x.fillStyle = '#fff'; x.beginPath(); x.arc(ix + hh * 0.22, iy - hh * 0.25, hh * 0.16, 0, 7); x.fill();
  // pálpebra descendo (cara de tédio)
  const yl = -hh * 1.1 + palp * hh * 1.9;
  x.fillStyle = cor.pele; x.fillRect(-ww * 1.3, -hh * 2, ww * 2.6, yl + hh * 2);
  x.restore();
  x.strokeStyle = cor.linha; x.lineCap = 'round';
  x.lineWidth = 8; x.beginPath(); x.moveTo(-ww * 1.08, yl * 0.5 + hh * 0.1); x.quadraticCurveTo(0, yl - 4, ww * 1.08, yl * 0.6 + hh * 0.1); x.stroke();
  x.lineWidth = 3.5; x.beginPath(); x.ellipse(0, 0, ww, hh, 0, 0.15 * Math.PI, 0.85 * Math.PI); x.stroke();
  x.restore();
}
function sobrancelha(x, cx, cy, s, sb, cor, larg = 0.11) {
  x.save(); x.translate(cx, cy - (sb?.alt ?? 0) * 0.05 * PXR); x.rotate((sb?.ang ?? 0) * s);
  x.strokeStyle = cor; x.lineCap = 'round'; x.lineWidth = 0.045 * PXR;
  x.beginPath(); x.moveTo(-larg * PXR * 0.55, 6); x.quadraticCurveTo(0, -4, larg * PXR * 0.55, 6); x.stroke();
  x.restore();
}
function boca(x, cx, cy, tipo, k, cor) {
  // k = px por unidade de boca
  x.save(); x.translate(cx, cy); x.lineCap = 'round'; x.lineJoin = 'round';
  const w = k, fill = (p, c = cor.boca) => { x.fillStyle = c; x.fill(p); x.strokeStyle = cor.bocaLinha; x.lineWidth = k * 0.16; x.stroke(p); };
  x.strokeStyle = cor.bocaLinha; x.lineWidth = k * 0.2;
  let presa = cor.presa;
  switch (tipo) {
    case 'fechada': x.beginPath(); x.moveTo(-w, 0); x.lineTo(w, 0); x.stroke(); break;
    case 'emburrada': x.beginPath(); x.moveTo(-w, w * 0.25); x.quadraticCurveTo(-w * 0.3, -w * 0.2, 0, -w * 0.05); x.quadraticCurveTo(w * 0.4, -w * 0.25, w, w * 0.25); x.stroke(); break;
    case 'sorrisoLado': x.beginPath(); x.moveTo(-w, w * 0.1); x.quadraticCurveTo(w * 0.2, w * 0.3, w * 1.1, -w * 0.4); x.stroke(); break;
    case 'sorriso': x.beginPath(); x.moveTo(-w * 1.1, -w * 0.2); x.quadraticCurveTo(0, w * 0.9, w * 1.1, -w * 0.2); x.stroke(); break;
    case 'o': { const p = new Path2D(); p.ellipse(0, w * 0.2, w * 0.45, w * 0.6, 0, 0, 7); fill(p); presa = false; break; }
    case 'grito': { const p = new Path2D(); p.moveTo(-w * 1.1, -w * 0.2); p.quadraticCurveTo(0, -w * 0.5, w * 1.1, -w * 0.2); p.quadraticCurveTo(w, w * 1.5, 0, w * 1.6); p.quadraticCurveTo(-w, w * 1.5, -w * 1.1, -w * 0.2); fill(p); x.fillStyle = cor.lingua; x.beginPath(); x.ellipse(0, w * 1.1, w * 0.55, w * 0.32, 0, 0, 7); x.fill(); x.fillStyle = '#fff'; x.fillRect(-w * 0.9, -w * 0.3, w * 1.8, w * 0.32); presa = false; break; }
    case 'dentes': { const p = new Path2D(); p.roundRect(-w, -w * 0.35, w * 2, w * 0.8, w * 0.2); fill(p, '#fff'); x.strokeStyle = cor.bocaLinha; x.lineWidth = k * 0.1; x.beginPath(); x.moveTo(-w, w * 0.05); x.lineTo(w, w * 0.05); x.stroke(); presa = false; break; }
    case 'm': { const p = new Path2D(); p.ellipse(0, w * 0.1, w * 0.55, w * 0.35, 0, 0, 7); fill(p); presa = false; break; }
    case 'g': { const p = new Path2D(); p.ellipse(0, w * 0.25, w * 0.8, w * 0.65, 0, 0, 7); fill(p); x.fillStyle = cor.lingua; x.beginPath(); x.ellipse(0, w * 0.6, w * 0.45, w * 0.25, 0, 0, 7); x.fill(); presa = false; break; }
    default: x.beginPath(); x.moveTo(-w, 0); x.lineTo(w, 0); x.stroke();
  }
  if (presa) { x.fillStyle = '#fff'; x.strokeStyle = cor.bocaLinha; x.lineWidth = k * 0.08; x.beginPath(); x.moveTo(w * 0.3, 0); x.lineTo(w * 0.62, 0); x.lineTo(w * 0.47, w * 0.6); x.closePath(); x.fill(); x.stroke(); }
  x.restore();
}

// ---------------- partes ----------------
function mao(cor, op = {}) {
  // mão desenhada apontando pra -y a partir do pulso; tipos trocam visibilidade
  const g = new THREE.Group();
  const mat = matPintado(cor, { manchas: 6, pontos: 400 });
  const cc = escurecer(cor, 0.5).getStyle();
  const s = op.escala ?? 1;
  const tipos = {};
  // aberta
  const ab = new THREE.Group();
  const palma = malha(new THREE.SphereGeometry(0.045 * s, 16, 12), mat, { corContorno: cc }); palma.scale.set(1, 1.05, 0.5); palma.position.y = -0.045 * s; ab.add(palma);
  [[-0.028, 0.04], [-0.01, 0.048], [0.01, 0.046], [0.028, 0.038]].forEach(([x, L]) => {
    const d = malha(new THREE.CapsuleGeometry(0.0095 * s, L * s, 4, 8), mat, { corContorno: cc, esp: 0.8 }); d.position.set(x * s, -0.085 * s - L * s / 2, 0); ab.add(d);
  });
  const pol = malha(new THREE.CapsuleGeometry(0.01 * s, 0.03 * s, 4, 8), mat, { corContorno: cc, esp: 0.8 }); pol.position.set(0.044 * s, -0.05 * s, 0.012 * s); pol.rotation.z = 0.8; ab.add(pol);
  g.add(ab); tipos.aberta = ab;
  // punho
  const pu = new THREE.Group();
  const bola = malha(new THREE.SphereGeometry(0.05 * s, 16, 12), mat, { corContorno: cc }); bola.scale.set(1, 1.1, 0.85); bola.position.y = -0.055 * s; pu.add(bola);
  [-0.027, -0.009, 0.009, 0.027].forEach((x) => { const n = malha(new THREE.SphereGeometry(0.012 * s, 8, 6), mat, { corContorno: cc, esp: 0.7 }); n.position.set(x * s, -0.085 * s, 0.03 * s); pu.add(n); });
  g.add(pu); tipos.punho = pu;
  // aponta
  const ap = new THREE.Group();
  const b2 = malha(new THREE.SphereGeometry(0.046 * s, 16, 12), mat, { corContorno: cc }); b2.scale.set(1, 1.05, 0.8); b2.position.y = -0.05 * s; ap.add(b2);
  const ind = malha(new THREE.CapsuleGeometry(0.0095 * s, 0.05 * s, 4, 8), mat, { corContorno: cc, esp: 0.8 }); ind.position.set(-0.02 * s, -0.12 * s, 0); ap.add(ind);
  g.add(ap); tipos.aponta = ap;
  g.userData.tipo = (t) => { for (const k in tipos) tipos[k].visible = k === (t === 'bolso' ? 'punho' : t); };
  g.userData.tipo('aberta');
  return g;
}

function cilindro(r1, r2, h, mat, op = {}) {
  const geo = new THREE.CylinderGeometry(r1, r2, h, op.lados ?? 18, op.anel ?? 4, op.aberto ?? false);
  geo.translate(0, -h / 2, 0); // pende pra baixo da junta
  if (op.serrilha) {
    const p = geo.attributes.position;
    for (let i = 0; i < p.count; i++) {
      const y = p.getY(i);
      if (y < -h + 0.001) { const a = Math.atan2(p.getZ(i), p.getX(i)); p.setY(i, y - Math.abs(Math.sin(a * op.serrilha)) * (op.serrilhaAlt ?? 0.02)); }
    }
    geo.computeVertexNormals();
  }
  return malha(geo, mat, op);
}

// ---------------- boneco ----------------
export function criarBoneco(cfg) {
  const C = {
    altura: 1.65, quadrilY: 0.8, coxa: 0.38, canela: 0.37, troncoAlt: 0.48, ombroX: 0.16, braco: 0.27, antebraco: 0.25,
    rBraco: 0.03, rCabeca: 0.17, peleCor: '#F5F2F9', camisaCor: '#2B2633', calcaCor: '#25212C', troncoR: 0.2, troncoZ: 0.62,
    ...cfg,
  };
  const raiz = new THREE.Group(); raiz.name = 'boneco';
  const J = {};
  const matPele = matPintado(C.peleCor, { manchas: 14, forcaMancha: 0.08, pontos: 600 });
  const matCamisa = matPintado(C.camisaCor, { manchas: 50, forcaMancha: 0.25, pinceladas: 40, texW: 512, texH: 512, lados: THREE.DoubleSide });
  const matCalca = matPintado(C.calcaCor, { manchas: 50, forcaMancha: 0.25, pinceladas: 50, texW: 512, texH: 512 });
  const corPeleC = escurecer(C.peleCor, C.peleContorno ?? 0.62).getStyle();
  const corPanoC = escurecer(C.camisaCor, 0.45).getStyle();

  // quadril (raiz do esqueleto)
  J.quadril = junta('quadril', raiz, 0, C.quadrilY, 0);
  const pelve = malha(new THREE.SphereGeometry(1, 20, 14), matCalca, { corContorno: escurecer(C.calcaCor, 0.45).getStyle() });
  pelve.scale.set(C.troncoR * 0.88, 0.13, C.troncoR * C.troncoZ * 0.95); pelve.position.y = 0.02; J.quadril.add(pelve);

  // pernas
  for (const [lado, s] of [['E', 1], ['D', -1]]) {
    const coxa = junta('coxa' + lado, J.quadril, s * C.troncoR * 0.45, -0.02, 0);
    const rT = C.rCoxa ?? 0.09, rJ = C.rJoelho ?? 0.088, rA = C.rTornozelo ?? 0.1;
    coxa.add(cilindro(rT, rJ, C.coxa, matCalca, { corContorno: corPanoC }));
    const joelho = junta('joelho' + lado, coxa, 0, -C.coxa, 0);
    const jb = malha(new THREE.SphereGeometry(rJ, 16, 10), matCalca, { contorno: false }); joelho.add(jb);
    const canela = cilindro(rJ, rA, C.canela, matCalca, { corContorno: corPanoC }); joelho.add(canela);
    if (C.cargo) {
      // franzido no tornozelo e bolsos cargo
      for (let i = 0; i < 2; i++) { const t = malha(new THREE.TorusGeometry(rA * 0.98, 0.012, 6, 20), matCalca, { corContorno: corPanoC, esp: 0.7 }); t.rotation.x = Math.PI / 2; t.position.y = -C.canela + 0.05 + i * 0.045; t.rotation.z = i * 0.3; joelho.add(t); }
      const matBolso = matPintado(escurecer(C.calcaCor, 1.25).getStyle(), { manchas: 10, pontos: 200, texW: 64, texH: 64 });
      const b = malha(new THREE.BoxGeometry(0.03, 0.13, 0.085), matBolso, { corContorno: corPanoC, esp: 0.8 }); b.position.set(s * (rT * 0.98), -C.coxa * 0.52, 0.0); coxa.add(b);
      const ab = malha(new THREE.BoxGeometry(0.036, 0.04, 0.092), matBolso, { corContorno: corPanoC, esp: 0.8 }); ab.position.set(s * (rT * 0.98 + 0.004), -C.coxa * 0.52 + 0.055, 0); coxa.add(ab);
      if (s < 0) { const b2 = malha(new THREE.BoxGeometry(0.03, 0.1, 0.075), matBolso, { corContorno: corPanoC, esp: 0.8 }); b2.position.set(s * (rJ * 1.02), -C.canela * 0.45, 0); joelho.add(b2); }
    }
    const pe = junta('pe' + lado, joelho, 0, -C.canela, 0);
    if (C.pata) {
      const p = malha(new THREE.SphereGeometry(1, 20, 12), matPintado(C.peleCor, { manchas: 8, pontos: 300, texW: 128, texH: 64, extra: (x, w, h) => { x.strokeStyle = escurecer(C.peleCor, 0.7).getStyle(); x.lineWidth = 3; for (const u of [0.2, 0.3]) { x.beginPath(); x.moveTo(w * u, h * 0.45); x.lineTo(w * u, h * 0.7); x.stroke(); } } }), { corContorno: corPeleC });
      p.scale.set(0.085, 0.055, 0.12); p.position.set(0, -0.01, 0.035); pe.add(p);
    } else {
      const matB = matPintado(C.botaCor ?? '#3a2a20', { manchas: 10, pontos: 300, texW: 64, texH: 64 });
      const p = malha(new THREE.SphereGeometry(1, 16, 10), matB, {}); p.scale.set(0.07, 0.05, 0.13); p.position.set(0, -0.0, 0.04); pe.add(p);
    }
    J['coxa' + lado] = coxa; J['joelho' + lado] = joelho; J['pe' + lado] = pe;
  }

  // tronco: camiseta/regata em torno (lathe), girando no quadril
  J.tronco = junta('tronco', J.quadril, 0, 0.02, 0);
  const R = C.troncoR, H = C.troncoAlt;
  const perfil = (C.perfilTronco ?? [[R * 1.06, -0.1], [R * 1.07, 0.02], [R * 1.02, H * 0.42], [R, H * 0.75], [R * 0.95, H * 0.9], [R * 0.74, H * 0.98], [R * 0.32, H * 1.03], [0.0001, H * 1.04]]).map(([r, y]) => new THREE.Vector2(r, y));
  const geoT = new THREE.LatheGeometry(perfil, 36);
  {
    const p = geoT.attributes.position, rr = rnd(C.semente ?? 3);
    const ruido = Array.from({ length: 40 }, () => rr());
    for (let i = 0; i < p.count; i++) {
      p.setZ(i, p.getZ(i) * C.troncoZ);
      if (C.barraRasgada && p.getY(i) < -0.09) {
        const a = Math.atan2(p.getZ(i), p.getX(i)) + Math.PI, k = Math.floor((a / (Math.PI * 2)) * 36);
        p.setY(i, p.getY(i) - (k % 2 ? 0.035 : 0) - ruido[k % 40] * 0.02 + Math.sin(a) * 0.02);
      }
    }
    geoT.computeVertexNormals();
  }
  const torso = malha(geoT, matCamisa, { corContorno: corPanoC });
  J.tronco.add(torso);
  if (C.gola) { const g = malha(new THREE.TorusGeometry(0.06, 0.012, 8, 24), matPintado(escurecer(C.camisaCor, 0.6).getStyle(), { manchas: 4, texW: 32, texH: 32 }), { contorno: false }); g.rotation.x = Math.PI / 2; g.position.y = H * 1.0; g.scale.set(1, C.troncoZ * 1.2, 1); J.tronco.add(g); }

  // pescoço + cabeça
  J.pescoco = junta('pescoco', J.tronco, 0, H * 1.0, 0);
  J.pescoco.add(cilindro(0.04, 0.045, 0.07, matPele, { corContorno: corPeleC }).translateY(0.07));
  J.cabeca = junta('cabeca', J.pescoco, 0, 0.06 + C.rCabeca * 0.92, 0);
  const rostoTex = canvasTex(2048, 1024, (x, w, h) => { x.fillStyle = C.peleCor; x.fillRect(0, 0, w, h); });
  const matRosto = new THREE.MeshStandardMaterial({ map: rostoTex, roughness: 0.92 });
  const cab = malha(new THREE.SphereGeometry(C.rCabeca, 48, 32), matRosto, { corContorno: corPeleC });
  cab.scale.set(1, C.cabecaY ?? 0.96, C.cabecaZ ?? 0.96);
  J.cabeca.add(cab);
  let focinhoTex = null;
  if (C.focinho) {
    focinhoTex = canvasTex(512, 256, (x, w, h) => { x.fillStyle = C.peleCor; x.fillRect(0, 0, w, h); });
    const f = malha(new THREE.SphereGeometry(0.07, 32, 20), new THREE.MeshStandardMaterial({ map: focinhoTex, roughness: 0.92 }), { corContorno: corPeleC, esp: 0.8 });
    f.scale.set(1.0, 0.78, 0.72); f.position.set(0, -C.rCabeca * 0.4, C.rCabeca * 0.77); J.cabeca.add(f);
  }
  C.acessoriosCabeca?.(J.cabeca, { malha, matPintado, escurecer, C });

  // braços
  for (const [lado, s] of [['E', 1], ['D', -1]]) {
    const ombro = junta('ombro' + lado, J.tronco, s * C.ombroX, H * 0.9, 0);
    const rb = C.rBraco;
    const sup = cilindro(rb * 1.08, rb, C.braco, matPele, { corContorno: corPeleC }); ombro.add(sup);
    if (C.musculo) { const m = malha(new THREE.SphereGeometry(rb * 1.5, 12, 10), matPele, { corContorno: corPeleC }); m.scale.set(1, 2.2, 1.1); m.position.y = -C.braco * 0.45; ombro.add(m); }
    if (C.manga) {
      const mg = cilindro(C.manga.r1, C.manga.r2, C.manga.h, matCamisa, { aberto: true, corContorno: corPanoC, serrilha: 9, serrilhaAlt: 0.025, lados: 24 });
      mg.position.y = 0.035; ombro.add(mg);
    }
    const cot = junta('cotovelo' + lado, ombro, 0, -C.braco, 0);
    cot.add(malha(new THREE.SphereGeometry(rb, 12, 10), matPele, { contorno: false }));
    cot.add(cilindro(rb, rb * 0.92, C.antebraco, matPele, { corContorno: corPeleC }));
    if (C.bracadeira) { const b = cilindro(rb * 1.35, rb * 1.3, 0.09, matPintado(C.bracadeira, { manchas: 8, texW: 64, texH: 64 }), {}); b.position.y = -C.antebraco + 0.11; cot.add(b); }
    const pulso = junta('mao' + lado, cot, 0, -C.antebraco, 0);
    const m = mao(C.peleCor, { escala: C.maoEscala ?? 1 }); if (s < 0) m.scale.x = -1; pulso.add(m);
    J['ombro' + lado] = ombro; J['cotovelo' + lado] = cot; J['mao' + lado] = pulso; J['maoMalha' + lado] = m;
  }

  // ---------- rosto ----------
  let ultimo = '';
  function rosto(e) {
    const k = JSON.stringify(e);
    if (k === ultimo) return; ultimo = k;
    const x = rostoTex.userData.ctx, w = 2048, h = 1024;
    pintarPele(x, w, h, C.peleCor);
    C.desenharRosto(x, e, { desenharOlho, sobrancelha, boca, PXR });
    rostoTex.needsUpdate = true;
    if (focinhoTex) {
      const f = focinhoTex.userData.ctx; pintarPele(f, 512, 256, C.peleCor);
      C.desenharFocinho?.(f, e, { boca });
      focinhoTex.needsUpdate = true;
    }
  }

  // ---------- pose ----------
  const ang = (o, a) => { if (!a) return; o.rotation.set(a[0] || 0, a[1] || 0, a[2] || 0); };
  function pose(P) {
    raiz.position.set(P.x ?? 0, P.y ?? 0, P.z ?? 0); raiz.rotation.y = P.giro ?? 0;
    J.quadril.position.y = C.quadrilY + (P.abaixa ?? 0);
    ang(J.quadril, P.quadril ?? [0, 0, 0]); ang(J.tronco, P.tronco ?? [0, 0, 0]); ang(J.pescoco, P.pescoco ?? [0, 0, 0]); ang(J.cabeca, P.cabeca ?? [0, 0, 0]);
    for (const L of ['E', 'D']) {
      ang(J['ombro' + L], P['ombro' + L] ?? [0, 0, 0]);
      J['cotovelo' + L].rotation.set(-(P['cotovelo' + L] ?? 0), 0, 0);
      ang(J['mao' + L], P['punho' + L] ?? [0, 0, 0]);
      J['maoMalha' + L].userData.tipo(P['mao' + L] ?? 'aberta');
      ang(J['coxa' + L], P['coxa' + L] ?? [0, 0, 0]);
      J['joelho' + L].rotation.set(P['joelho' + L] ?? 0, 0, 0);
      J['pe' + L].rotation.set(P['pe' + L] ?? 0, 0, 0);
    }
    if (P.rosto) rosto(P.rosto);
  }
  raiz.traverse((o) => { if (o.isMesh && !o.userData.contorno) { o.castShadow = true; } });
  return { raiz, J, C, pose, rosto };
}

function pintarPele(x, w, h, cor) {
  x.fillStyle = cor; x.fillRect(0, 0, w, h);
  const r = rnd(11), c = new THREE.Color(cor);
  for (let i = 0; i < 60; i++) {
    const rr = w * 0.04 * (0.5 + r()), px = r() * w, py = r() * h;
    const g = x.createRadialGradient(px, py, 0, px, py, rr); const f = 1 + (r() - 0.5) * 0.06;
    g.addColorStop(0, `rgba(${Math.min(255, c.r * 255 * f) | 0},${Math.min(255, c.g * 255 * f) | 0},${Math.min(255, c.b * 255 * f) | 0},0.6)`); g.addColorStop(1, 'rgba(0,0,0,0)');
    x.fillStyle = g; x.fillRect(px - rr, py - rr, rr * 2, rr * 2);
  }
}

// ---------------- o bode (nosso protagonista) ----------------
export function criarBode() {
  const COR = { pele: '#F4F1F8', linha: '#2A2032', iris: '#F2B825', irisLinha: '#a8780c', pupila: '#22161F', marca: '#141018', sobr: '#9A8FB0', boca: '#4A1C2A', bocaLinha: '#3a1a2e', lingua: '#D9677A', nariz: '#B9A6C8' };
  const b = criarBoneco({
    peleCor: COR.pele, peleContorno: 0.68, camisaCor: '#3A3346', calcaCor: '#2E2A38', cargo: true, pata: true, focinho: true, gola: true, barraRasgada: true,
    manga: { r1: 0.066, r2: 0.082, h: 0.15 }, rBraco: 0.027, rCoxa: 0.088, rJoelho: 0.088, rTornozelo: 0.105,
    troncoR: 0.17, troncoZ: 0.66, troncoAlt: 0.42, quadrilY: 0.7, coxa: 0.33, canela: 0.33, rCabeca: 0.2, ombroX: 0.148, braco: 0.24, antebraco: 0.22,
    desenharRosto(x, e, F) {
      const cx = 512, cy = 512, sep = 0.36 * F.PXR, ey = cy + 0.02 * F.PXR;
      const ox = (e.virarRosto ?? 0) * 0;
      for (const s of [-1, 1]) {
        const ex = cx + s * sep + ox;
        F.desenharOlho(x, ex, ey, s, e, { pele: COR.pele, linha: COR.linha, iris: COR.iris, irisLinha: COR.irisLinha, pupila: COR.pupila });
        // marcas pretas embaixo dos olhos (do design)
        x.fillStyle = COR.marca;
        const mx = ex + s * 0.015 * F.PXR, my = ey + 0.075 * F.PXR;
        x.beginPath(); x.moveTo(mx - 9, my); x.lineTo(mx + 7, my); x.lineTo(mx - 1, my + 0.2 * F.PXR); x.closePath(); x.fill();
        x.beginPath(); x.moveTo(mx + s * 26, my - 2); x.lineTo(mx + s * 34, my - 2); x.lineTo(mx + s * 31, my + 0.12 * F.PXR); x.closePath(); x.fill();
        // bochecha
        const g = x.createRadialGradient(ex + s * 20, ey + 0.17 * F.PXR, 0, ex + s * 20, ey + 0.17 * F.PXR, 50); g.addColorStop(0, 'rgba(230,170,200,0.35)'); g.addColorStop(1, 'rgba(230,170,200,0)');
        x.fillStyle = g; x.fillRect(ex - 80, ey, 200, 160);
        F.sobrancelha(x, ex + s * 4, ey - 0.13 * F.PXR, s, s < 0 ? e.sobrE : e.sobrD, COR.sobr, 0.13);
      }
    },
    desenharFocinho(x, e, F) {
      // focinho: frente no x=128,y=128 (81 px/rad)
      const cx = 128, cy = 128;
      const n = new Path2D(); n.moveTo(cx - 13, cy - 26); n.quadraticCurveTo(cx, cy - 31, cx + 13, cy - 26); n.quadraticCurveTo(cx + 3, cy - 12, cx, cy - 12); n.quadraticCurveTo(cx - 3, cy - 12, cx - 13, cy - 26); n.closePath();
      x.fillStyle = COR.nariz; x.fill(n); x.strokeStyle = '#7a5c82'; x.lineWidth = 3; x.stroke(n);
      x.strokeStyle = '#a593b8'; x.lineWidth = 3; x.beginPath(); x.moveTo(cx, cy - 11); x.lineTo(cx, cy - 2); x.stroke();
      F.boca(x, cx, cy + 8, e.boca ?? 'emburrada', 13, { boca: COR.boca, bocaLinha: COR.bocaLinha, lingua: COR.lingua, presa: e.presa !== false });
    },
    acessoriosCabeca(cabeca, { malha, matPintado, escurecer, C }) {
      // tudo desenhado pra cabeça de raio 0.175 e escalado pro raio real
      const rC = 0.175, cab = new THREE.Group(); cab.scale.setScalar(C.rCabeca / rC); cabeca.add(cab);
      const corCab = '#EEEAF5', corCabC = '#8d82a6';
      const matCab = matPintado(corCab, { manchas: 20, forcaMancha: 0.1, pontos: 300, texW: 256, texH: 256 });
      // orelhas de bode: largas, chatas, caídas pro lado
      for (const s of [-1, 1]) {
        const piv = new THREE.Group(); piv.position.set(s * rC * 0.86, -rC * 0.05, -0.01); piv.rotation.z = s * 1.0; piv.rotation.y = s * -0.25; cab.add(piv);
        const o = malha(new THREE.SphereGeometry(1, 20, 14), matPintado('#F4F1F8', { manchas: 8, texW: 64, texH: 64, extra: (x, w, h) => { x.fillStyle = 'rgba(214,196,226,0.7)'; x.beginPath(); x.ellipse(w * 0.25, h * 0.55, w * 0.08, h * 0.3, 0, 0, 7); x.fill(); } }), { corContorno: '#a79cbc' });
        o.scale.set(0.05, 0.13, 0.022); o.position.y = -0.115; piv.add(o);
        piv.name = 'orelha' + (s > 0 ? 'E' : 'D');
      }
      // chifres: tubo afinando, curvando pra trás e pra fora
      const matChifre = matPintado('#A89EBB', { manchas: 10, texW: 64, texH: 128, extra: (x, w, h) => { x.strokeStyle = 'rgba(80,70,100,0.55)'; x.lineWidth = 4; for (let y = 10; y < h * 0.85; y += 16) { x.beginPath(); x.moveTo(0, y); x.lineTo(w, y + 3); x.stroke(); } } });
      for (const s of [-1, 1]) {
        const curva = new THREE.CatmullRomCurve3([V(s * 0.06, 0.125, 0.04), V(s * 0.09, 0.2, 0.02), V(s * 0.15, 0.25, -0.05), V(s * 0.22, 0.23, -0.12), V(s * 0.25, 0.17, -0.13)]);
        const ch = malha(tuboAfinado(curva, (t) => 0.034 * (1 - t * 0.82) + 0.004, 28, 12), matChifre, { corContorno: '#4e4562' });
        cab.add(ch);
      }
      // cabelo: tampa + nuca + mechas pontudas bagunçadas
      const tampa = malha(new THREE.SphereGeometry(rC * 1.06, 40, 24, 0, Math.PI * 2, 0, Math.PI * 0.47), matCab, { corContorno: corCabC });
      tampa.scale.set(1.02, 1.0, 1.0); tampa.rotation.x = -0.42; tampa.position.set(0, 0.0, -0.005); cab.add(tampa);
      const nuca = malha(new THREE.SphereGeometry(rC * 1.07, 32, 20, Math.PI * 0.85, Math.PI * 1.3, Math.PI * 0.3, Math.PI * 0.42), matCab, { corContorno: corCabC });
      cab.add(nuca);
      const r = rnd(5);
      const mecha = (az, pol, dir, h, rad, achata = 0.55, rot = 0) => {
        const geo = new THREE.ConeGeometry(rad, h, 8, 1); geo.translate(0, h / 2, 0);
        const m = malha(geo, matCab, { corContorno: corCabC, esp: 0.8 });
        const base = V(Math.sin(pol) * Math.sin(az), Math.cos(pol), Math.sin(pol) * Math.cos(az)).multiplyScalar(rC * 1.0);
        m.position.copy(base);
        m.quaternion.setFromUnitVectors(CIMA, dir.clone().normalize());
        m.rotateY(rot); m.scale.set(1, 1, achata);
        cab.add(m); return m;
      };
      // franja: mechas caindo na testa (tampa a testa até perto dos olhos)
      for (const [az, h] of [[-0.66, 0.42], [-0.42, 0.5], [-0.18, 0.46], [0.05, 0.6], [0.28, 0.46], [0.5, 0.5], [0.72, 0.4]]) {
        const out = V(Math.sin(az), 0, Math.cos(az));
        const m = mecha(az, Math.PI * 0.17, V(out.x * 0.3, -1, out.z * 0.3 + 0.55), h * rC, 0.22 * rC, 0.4);
        m.position.add(out.clone().multiplyScalar(0.02)).add(V(0, 0.0, 0));
      }
      // laterais: caem até o queixo, por fora das bochechas
      for (const s of [-1, 1]) for (const [az, pol, h, ab] of [[1.05, 0.42, 0.2, 0.3], [1.35, 0.4, 0.22, 0.45], [1.65, 0.42, 0.2, 0.55], [1.95, 0.45, 0.18, 0.5]]) {
        const a = s * az, out = V(Math.sin(a), 0, Math.cos(a));
        mecha(a, Math.PI * pol, V(out.x * ab, -1, out.z * ab), h, 0.05, 0.5);
      }
      // trás
      for (const az of [2.3, 2.7, 3.14, 3.58, 3.98]) { const out = V(Math.sin(az), 0, Math.cos(az)); mecha(az, Math.PI * 0.55, V(out.x * 0.5, -1, out.z * 0.5), 0.13, 0.05, 0.55); }
      // topo bagunçado: pontas pra cima e pros lados
      for (let i = 0; i < 11; i++) {
        const az = (i / 11) * Math.PI * 2 + r() * 0.3, pol = Math.PI * (0.18 + r() * 0.16);
        const out = V(Math.sin(az), 0, Math.cos(az));
        mecha(az, pol, V(out.x * 1.2, 0.45 + r() * 0.5, out.z * 1.2), 0.08 + r() * 0.05, 0.045, 0.55);
      }
      // mechinha rebelde (ahoge)
      const ah = new THREE.CatmullRomCurve3([V(0.0, rC * 1.02, 0.02), V(0.01, rC * 1.35, 0.03), V(0.06, rC * 1.45, 0.02), V(0.07, rC * 1.33, 0.02)]);
      cab.add(malha(tuboAfinado(ah, (t) => 0.012 * (1 - t * 0.7), 16, 6), matCab, { corContorno: corCabC, esp: 0.7 }));
    },
  });
  return b;
}

// ---------------- adversário: Brutus (grandão da guilda) ----------------
export function criarBrutus() {
  const COR = { pele: '#C98B5F', linha: '#2a160e', pupila: '#1c120d', sobr: '#3a2416', barba: '#4a2e1c', boca: '#5a1c22', bocaLinha: '#2a1010', lingua: '#c75a5a' };
  return criarBoneco({
    peleCor: COR.pele, camisaCor: '#7B3B2C', calcaCor: '#3C4256', gola: false, pata: false, botaCor: '#3b2a1e',
    rBraco: 0.052, musculo: true, troncoR: 0.26, troncoZ: 0.66, troncoAlt: 0.55, quadrilY: 0.9, coxa: 0.43, canela: 0.42,
    rCoxa: 0.1, rJoelho: 0.092, rTornozelo: 0.092, rCabeca: 0.165, ombroX: 0.25, braco: 0.31, antebraco: 0.29, maoEscala: 1.3,
    bracadeira: '#5a3a24', cabecaY: 1.0,
    perfilTronco: [[0.2, -0.06], [0.21, 0.06], [0.25, 0.25], [0.28, 0.42], [0.27, 0.5], [0.16, 0.55], [0.07, 0.57], [0.0001, 0.575]],
    desenharRosto(x, e, F) {
      const cx = 512, cy = 512, sep = 0.33 * F.PXR, ey = cy;
      // barba curta e cabelo raspado (topo mais escuro)
      x.fillStyle = 'rgba(40,24,14,0.55)'; x.fillRect(0, 0, 2048, cy - 0.45 * F.PXR);
      x.fillStyle = COR.barba; x.beginPath(); x.ellipse(cx, cy + 0.42 * F.PXR, 0.36 * F.PXR, 0.24 * F.PXR, 0, 0, Math.PI); x.fill();
      x.beginPath(); x.ellipse(cx, cy + 0.36 * F.PXR, 0.36 * F.PXR, 0.1 * F.PXR, 0, Math.PI, Math.PI * 2); x.fill();
      for (const s of [-1, 1]) {
        const ex = cx + s * sep;
        F.desenharOlho(x, ex, ey, s, { ...e, olhoW: 0.075, olhoH: 0.06 }, { pele: COR.pele, linha: COR.linha, pupila: COR.pupila });
        F.sobrancelha(x, ex, ey - 0.12 * F.PXR, s, s < 0 ? e.sobrE : e.sobrD, COR.sobr, 0.14);
      }
      // nariz
      x.strokeStyle = '#8a5434'; x.lineWidth = 6; x.lineCap = 'round'; x.beginPath(); x.moveTo(cx + 6, cy + 0.06 * F.PXR); x.quadraticCurveTo(cx + 22, cy + 0.2 * F.PXR, cx - 4, cy + 0.22 * F.PXR); x.stroke();
      F.boca(x, cx, cy + 0.34 * F.PXR, e.boca ?? 'fechada', 34, { boca: COR.boca, bocaLinha: COR.bocaLinha, lingua: COR.lingua, presa: false });
    },
  });
}

export const EXPR = {
  tedio: { palpebra: 0.55, sobrE: { ang: 0.05, alt: -0.3 }, sobrD: { ang: 0.05, alt: -0.3 }, boca: 'emburrada' },
  neutro: { palpebra: 0.25, sobrE: { ang: 0, alt: 0 }, sobrD: { ang: 0, alt: 0 }, boca: 'fechada' },
  bravo: { palpebra: 0.3, sobrE: { ang: -0.5, alt: -0.5 }, sobrD: { ang: -0.5, alt: -0.5 }, boca: 'dentes' },
  determinado: { palpebra: 0.35, sobrE: { ang: -0.35, alt: -0.3 }, sobrD: { ang: -0.35, alt: -0.3 }, boca: 'fechada' },
  surpreso: { palpebra: 0, arregalado: 1, sobrE: { ang: 0.2, alt: 1.0 }, sobrD: { ang: 0.2, alt: 1.0 }, boca: 'o' },
  confiante: { palpebra: 0.4, sobrE: { ang: -0.2, alt: -0.1 }, sobrD: { ang: 0.15, alt: 0.3 }, boca: 'sorrisoLado' },
  grito: { palpebra: 0.1, sobrE: { ang: -0.55, alt: -0.4 }, sobrD: { ang: -0.55, alt: -0.4 }, boca: 'grito' },
  dor: { palpebra: 1, sobrE: { ang: 0.5, alt: 0.2 }, sobrD: { ang: 0.5, alt: 0.2 }, boca: 'grito' },
};
