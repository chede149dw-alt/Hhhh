// Cenário 3D: a arena de treino no subsolo da guilda (nosso lugar, não o do vídeo).
// Chão de areia pisada, cerca de tábuas com postes e faixas de ferro, arquibancada de madeira,
// salão de pedra com arcos, estandartes com o brasão da guilda (chifres + estrela), lustres de velas,
// janelas altas com feixes de luz e poeira no ar. Texturas pintadas em canvas.
import { THREE, canvasTex, pintar, rnd, escurecer } from './base.js';

const TAU = Math.PI * 2;

// ---------- texturas ----------
function texAreia() {
  return canvasTex(1024, 1024, (x, w, h) => {
    pintar(x, w, h, '#C9A77A', { manchas: 120, tamMancha: 0.08, forcaMancha: 0.14, pontos: 26000, forcaPonto: 0.3, semente: 3 });
    const r = rnd(9);
    // marcas de rastelo e de pé
    x.strokeStyle = 'rgba(120,90,60,0.18)'; x.lineWidth = 2;
    for (let i = 0; i < 60; i++) { const y = r() * h, x0 = r() * w; x.beginPath(); x.moveTo(x0, y); x.bezierCurveTo(x0 + 40, y + 6, x0 + 90, y - 6, x0 + 140 + r() * 100, y + (r() - 0.5) * 14); x.stroke(); }
    for (let i = 0; i < 40; i++) { const px = r() * w, py = r() * h, a = r() * TAU; x.save(); x.translate(px, py); x.rotate(a); x.fillStyle = 'rgba(100,72,48,0.16)'; x.beginPath(); x.ellipse(0, 0, 9, 18, 0, 0, TAU); x.fill(); x.beginPath(); x.ellipse(2, 26, 8, 9, 0, 0, TAU); x.fill(); x.restore(); }
    // palha
    for (let i = 0; i < 160; i++) { x.strokeStyle = `rgba(${210 + r() * 30 | 0},${170 + r() * 30 | 0},90,0.55)`; x.lineWidth = 1.5; const px = r() * w, py = r() * h, a = r() * TAU, L = 8 + r() * 16; x.beginPath(); x.moveTo(px, py); x.lineTo(px + Math.cos(a) * L, py + Math.sin(a) * L); x.stroke(); }
  }, [9, 9]);
}
function texMancha() { // círculo pisado escuro no meio + borda clara: decalque por cima da areia
  return canvasTex(1024, 1024, (x, w, h) => {
    x.clearRect(0, 0, w, h);
    const g = x.createRadialGradient(w / 2, h / 2, w * 0.05, w / 2, h / 2, w * 0.5);
    g.addColorStop(0, 'rgba(90,62,40,0.35)'); g.addColorStop(0.55, 'rgba(110,80,52,0.22)'); g.addColorStop(0.8, 'rgba(255,235,200,0.10)'); g.addColorStop(1, 'rgba(0,0,0,0)');
    x.fillStyle = g; x.fillRect(0, 0, w, h);
    const r = rnd(4);
    for (let i = 0; i < 30; i++) { const a = r() * TAU, d = r() * w * 0.4, px = w / 2 + Math.cos(a) * d, py = h / 2 + Math.sin(a) * d, rr = 20 + r() * 60; const gg = x.createRadialGradient(px, py, 0, px, py, rr); gg.addColorStop(0, 'rgba(80,50,30,0.25)'); gg.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = gg; x.fillRect(px - rr, py - rr, rr * 2, rr * 2); }
    // círculo riscado de giz da arena
    x.strokeStyle = 'rgba(250,240,220,0.35)'; x.lineWidth = 7; x.setLineDash([40, 18]); x.beginPath(); x.arc(w / 2, h / 2, w * 0.36, 0, TAU); x.stroke();
  });
}
function texTabuas(cor = '#8A5E3A', vertical = true, n = 8) {
  return canvasTex(512, 512, (x, w, h) => {
    pintar(x, w, h, cor, { manchas: 40, forcaMancha: 0.25, pontos: 5000, pinceladas: 0, semente: 21 });
    const r = rnd(13), lw = (vertical ? w : h) / n;
    for (let i = 0; i < n; i++) {
      const f = 0.85 + r() * 0.3;
      x.fillStyle = `rgba(${f > 1 ? 255 : 0},${f > 1 ? 230 : 0},${f > 1 ? 200 : 0},${Math.abs(f - 1) * 0.5})`;
      if (vertical) x.fillRect(i * lw, 0, lw, h); else x.fillRect(0, i * lw, w, lw);
      // veios
      x.strokeStyle = 'rgba(60,35,20,0.25)'; x.lineWidth = 1.5;
      for (let k = 0; k < 5; k++) { x.beginPath(); if (vertical) { const xx = i * lw + r() * lw; x.moveTo(xx, 0); x.bezierCurveTo(xx + 6, h * 0.3, xx - 6, h * 0.6, xx + 3, h); } else { const yy = i * lw + r() * lw; x.moveTo(0, yy); x.bezierCurveTo(w * 0.3, yy + 5, w * 0.6, yy - 5, w, yy + 2); } x.stroke(); }
      // nó
      if (r() > 0.5) { x.fillStyle = 'rgba(60,35,20,0.45)'; x.beginPath(); x.ellipse(vertical ? i * lw + lw / 2 : r() * w, vertical ? r() * h : i * lw + lw / 2, 5, 9, vertical ? 0 : Math.PI / 2, 0, TAU); x.fill(); }
      // emenda escura
      x.fillStyle = 'rgba(25,14,8,0.85)'; if (vertical) x.fillRect(i * lw, 0, 3, h); else x.fillRect(0, i * lw, w, 3);
    }
  });
}
function texPedra(cor = '#8E8272') {
  return canvasTex(1024, 1024, (x, w, h) => {
    pintar(x, w, h, cor, { manchas: 60, forcaMancha: 0.2, pontos: 12000, semente: 31 });
    const r = rnd(17), linhas = 8, bh = h / linhas;
    for (let j = 0; j < linhas; j++) {
      let xx = (j % 2) * -60;
      while (xx < w) {
        const bw = 110 + r() * 90, f = 0.86 + r() * 0.26;
        x.fillStyle = f > 1 ? `rgba(255,240,220,${(f - 1) * 0.6})` : `rgba(20,14,10,${(1 - f) * 0.6})`;
        x.fillRect(xx + 4, j * bh + 4, bw - 8, bh - 8);
        // canto iluminado em cima, sombra embaixo
        x.fillStyle = 'rgba(255,240,215,0.12)'; x.fillRect(xx + 4, j * bh + 4, bw - 8, 6);
        x.fillStyle = 'rgba(20,12,8,0.25)'; x.fillRect(xx + 4, j * bh + bh - 12, bw - 8, 8);
        x.strokeStyle = 'rgba(35,25,18,0.9)'; x.lineWidth = 5; x.strokeRect(xx + 2, j * bh + 2, bw - 4, bh - 4);
        // trinca
        if (r() > 0.8) { x.strokeStyle = 'rgba(35,25,18,0.6)'; x.lineWidth = 2; x.beginPath(); x.moveTo(xx + r() * bw, j * bh + 6); x.lineTo(xx + r() * bw, j * bh + bh * 0.5); x.lineTo(xx + r() * bw, j * bh + bh - 6); x.stroke(); }
        xx += bw;
      }
    }
    // escorrido de umidade
    for (let i = 0; i < 25; i++) { const px = r() * w; const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, 'rgba(30,25,20,0.0)'); g.addColorStop(0.4 + r() * 0.3, 'rgba(30,25,20,0.18)'); g.addColorStop(1, 'rgba(30,25,20,0.0)'); x.fillStyle = g; x.fillRect(px, 0, 8 + r() * 20, h); }
  });
}
function texEstandarte(cor = '#7E2A2A') {
  return canvasTex(256, 640, (x, w, h) => {
    pintar(x, w, h, cor, { manchas: 20, forcaMancha: 0.25, pontos: 2000, semente: 5 });
    // borda dourada e ponta em V
    x.strokeStyle = '#D9A63E'; x.lineWidth = 10; x.strokeRect(14, 14, w - 28, h - 120);
    x.fillStyle = '#D9A63E';
    // brasão: escudo com chifres e estrela
    x.save(); x.translate(w / 2, h * 0.4);
    x.fillStyle = '#2b2233'; x.beginPath(); x.moveTo(-70, -80); x.lineTo(70, -80); x.lineTo(70, 10); x.quadraticCurveTo(70, 80, 0, 110); x.quadraticCurveTo(-70, 80, -70, 10); x.closePath(); x.fill();
    x.strokeStyle = '#D9A63E'; x.lineWidth = 8; x.stroke();
    x.fillStyle = '#E8D9B0';
    for (const s of [-1, 1]) { x.beginPath(); x.moveTo(s * 18, -50); x.quadraticCurveTo(s * 70, -120, s * 95, -60); x.quadraticCurveTo(s * 66, -90, s * 34, -40); x.closePath(); x.fill(); }
    x.fillStyle = '#F2C230'; x.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + (i * Math.PI) / 5, rr = i % 2 ? 18 : 42; x.lineTo(Math.cos(a) * rr, 10 + Math.sin(a) * rr); } x.closePath(); x.fill();
    x.restore();
    // recorte da ponta (transparente)
    x.globalCompositeOperation = 'destination-out'; x.beginPath(); x.moveTo(0, h); x.lineTo(w / 2, h - 90); x.lineTo(w, h); x.closePath(); x.fill(); x.globalCompositeOperation = 'source-over';
  });
}
function texFeixe() {
  return canvasTex(64, 256, (x, w, h) => {
    const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, 'rgba(255,225,170,0.55)'); g.addColorStop(1, 'rgba(255,215,160,0)');
    x.fillStyle = g; x.fillRect(0, 0, w, h);
    const g2 = x.createLinearGradient(0, 0, w, 0); g2.addColorStop(0, 'rgba(0,0,0,1)'); g2.addColorStop(0.2, 'rgba(0,0,0,0)'); g2.addColorStop(0.8, 'rgba(0,0,0,0)'); g2.addColorStop(1, 'rgba(0,0,0,1)');
    x.globalCompositeOperation = 'destination-out'; x.fillStyle = g2; x.fillRect(0, 0, w, h);
  });
}

const std = (map, op = {}) => new THREE.MeshStandardMaterial({ map, roughness: 0.95, metalness: 0, ...op });
function caixa(w, h, d, mat, x, y, z, ry = 0, sombra = true) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); m.rotation.y = ry; m.castShadow = sombra; m.receiveShadow = true; return m;
}

// ---------- montagem ----------
export function criarArena(cena, op = {}) {
  const A = { grupo: new THREE.Group(), luzes: {}, poeira: null, feixes: [], velas: [] };
  const G = A.grupo; cena.add(G);
  const R = op.raio ?? 5.2; // raio da arena (cerca)

  // chão
  const areia = new THREE.Mesh(new THREE.CircleGeometry(16, 96), std(texAreia()));
  areia.rotation.x = -Math.PI / 2; areia.receiveShadow = true; G.add(areia);
  const dec = new THREE.Mesh(new THREE.CircleGeometry(R, 96), new THREE.MeshStandardMaterial({ map: texMancha(), transparent: true, depthWrite: false, roughness: 1 }));
  dec.rotation.x = -Math.PI / 2; dec.position.y = 0.004; dec.receiveShadow = true; G.add(dec);

  // cerca: tábuas verticais em anel + postes com faixas de ferro + corrimão
  const matTab = std(texTabuas('#86593A', true, 10));
  matTab.map.wrapS = THREE.RepeatWrapping; matTab.map.repeat.set(14, 1);
  const cerca = new THREE.Mesh(new THREE.CylinderGeometry(R, R, 1.15, 120, 1, true), matTab);
  cerca.material.side = THREE.DoubleSide; cerca.position.y = 0.575; cerca.castShadow = true; cerca.receiveShadow = true; G.add(cerca);
  const matPoste = std(texTabuas('#5E3D26', true, 3));
  const matFerro = new THREE.MeshStandardMaterial({ color: '#3a3836', roughness: 0.6, metalness: 0.6 });
  const nPostes = 18;
  for (let i = 0; i < nPostes; i++) {
    const a = (i / nPostes) * TAU, x = Math.sin(a) * R, z = Math.cos(a) * R;
    G.add(caixa(0.2, 1.5, 0.2, matPoste, x, 0.75, z, a));
    for (const y of [0.35, 1.05]) G.add(caixa(0.23, 0.06, 0.23, matFerro, x, y, z, a, false));
  }
  const corr = new THREE.Mesh(new THREE.TorusGeometry(R, 0.06, 8, 120), matPoste); corr.rotation.x = Math.PI / 2; corr.position.y = 1.18; corr.castShadow = true; G.add(corr);

  // arquibancada: 4 degraus de madeira em anel
  const matBanco = std(texTabuas('#7A5236', false, 6)); matBanco.map.wrapS = THREE.RepeatWrapping; matBanco.map.repeat.set(20, 1);
  for (let k = 0; k < 4; k++) {
    const r0 = R + 0.6 + k * 0.85, y = 0.35 + k * 0.45;
    const esp = new THREE.Mesh(new THREE.CylinderGeometry(r0, r0, y * 2, 120, 1, true), matTab);
    esp.material = matTab; esp.position.y = y; esp.receiveShadow = true; G.add(esp);
    const tampo = new THREE.Mesh(new THREE.RingGeometry(r0, r0 + 0.86, 120, 1), matBanco);
    tampo.rotation.x = -Math.PI / 2; tampo.position.y = y * 2; tampo.receiveShadow = true; G.add(tampo);
  }
  A.raioPlateia = (k) => R + 1.0 + k * 0.85; A.alturaPlateia = (k) => 0.7 + k * 0.9;

  // salão de pedra: parede cilíndrica alta com pilares, arcos escuros e estandartes
  const matPedra = std(texPedra()); matPedra.map.wrapS = matPedra.map.wrapT = THREE.RepeatWrapping; matPedra.map.repeat.set(10, 2);
  matPedra.side = THREE.BackSide;
  const RP = R + 5.2;
  const parede = new THREE.Mesh(new THREE.CylinderGeometry(RP, RP, 12, 96, 1, true), matPedra); parede.position.y = 6; parede.receiveShadow = true; G.add(parede);
  const matPilar = std(texPedra('#9A8C7A')); matPilar.map.wrapS = matPilar.map.wrapT = THREE.RepeatWrapping; matPilar.map.repeat.set(1, 3);
  const matArco = new THREE.MeshBasicMaterial({ color: '#1a120e' });
  const matEst = [std(texEstandarte('#7E2A2A'), { side: THREE.DoubleSide, transparent: true, alphaTest: 0.5 }), std(texEstandarte('#2E3F6E'), { side: THREE.DoubleSide, transparent: true, alphaTest: 0.5 })];
  const nP = 12;
  for (let i = 0; i < nP; i++) {
    const a = (i / nP) * TAU, x = Math.sin(a) * (RP - 0.4), z = Math.cos(a) * (RP - 0.4);
    const p = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.55, 12, 16), matPilar); p.position.set(x, 6, z); p.castShadow = true; p.receiveShadow = true; G.add(p);
    // arco escuro entre pilares (porta/nicho)
    const a2 = a + TAU / nP / 2, xa = Math.sin(a2) * (RP - 0.05), za = Math.cos(a2) * (RP - 0.05);
    const arco = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 3.4), matArco); arco.position.set(xa, 3.4, za); arco.lookAt(0, 3.4, 0); G.add(arco);
    const topo = new THREE.Mesh(new THREE.CircleGeometry(1.1, 24, 0, Math.PI), matArco); topo.position.set(xa, 5.1, za); topo.lookAt(0, 5.1, 0); G.add(topo);
    // janela alta brilhante (fonte dos feixes) e estandarte
    if (i % 2 === 0) {
      const jan = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 1.8), new THREE.MeshBasicMaterial({ color: '#ffe6b8', toneMapped: false }));
      jan.position.set(xa * 0.995, 9.2, za * 0.995); jan.lookAt(0, 9.2, 0); G.add(jan);
    } else {
      const est = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 3.25), matEst[(i >> 1) % 2]);
      est.position.set(xa * 0.985, 8.6, za * 0.985); est.lookAt(0, 8.6, 0); G.add(est);
    }
  }
  // teto: vigas escuras
  const matViga = std(texTabuas('#4A3020', false, 2));
  for (let i = 0; i < 6; i++) { const v = caixa(RP * 2, 0.4, 0.35, matViga, 0, 11.4, 0, (i / 6) * Math.PI, false); G.add(v); }
  const teto = new THREE.Mesh(new THREE.CircleGeometry(RP, 48), new THREE.MeshStandardMaterial({ color: '#2a1d16', roughness: 1, side: THREE.DoubleSide })); teto.rotation.x = Math.PI / 2; teto.position.y = 11.8; G.add(teto);

  // lustres de vela (4) com corrente
  const matVela = new THREE.MeshBasicMaterial({ color: '#fff0c8', toneMapped: false });
  const lustres = [[-2.6, 6.6, -1.5], [2.8, 6.8, 1.2], [0.4, 7.1, 3.2], [-0.8, 6.9, -3.6]];
  for (const [x, y, z] of lustres) {
    const aro = new THREE.Mesh(new THREE.TorusGeometry(0.55, 0.04, 6, 32), matFerro); aro.rotation.x = Math.PI / 2; aro.position.set(x, y, z); G.add(aro);
    const cor = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.012, 11.8 - y, 4), matFerro); cor.position.set(x, (11.8 + y) / 2, z); G.add(cor);
    for (let k = 0; k < 8; k++) { const a = (k / 8) * TAU; const v = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 0.14, 6), new THREE.MeshStandardMaterial({ color: '#efe2c4' })); v.position.set(x + Math.cos(a) * 0.55, y + 0.09, z + Math.sin(a) * 0.55); G.add(v); const ch = new THREE.Mesh(new THREE.SphereGeometry(0.03, 6, 6), matVela); ch.position.set(v.position.x, y + 0.2, v.position.z); ch.scale.y = 1.6; G.add(ch); A.velas.push(ch); }
    const pl = new THREE.PointLight('#ffb766', 9, 9, 1.6); pl.position.set(x, y - 0.1, z); G.add(pl);
  }
  // tochas nos postes da cerca (a cada 3)
  for (let i = 0; i < nPostes; i += 3) {
    const a = (i / nPostes) * TAU + 0.02, x = Math.sin(a) * (R - 0.05), z = Math.cos(a) * (R - 0.05);
    const ch = new THREE.Mesh(new THREE.ConeGeometry(0.06, 0.2, 8), new THREE.MeshBasicMaterial({ color: '#ffb347', toneMapped: false })); ch.position.set(x, 1.68, z); G.add(ch); A.velas.push(ch);
    G.add(caixa(0.05, 0.25, 0.05, matPoste, x, 1.52, z, 0, false));
    const pl = new THREE.PointLight('#ff9a40', 2.2, 4.5, 1.8); pl.position.set(x * 0.97, 1.75, z * 0.97); G.add(pl);
  }

  // luz: sol de fim de tarde entrando pelas janelas (quente, rasante), céu de dentro azulado, rebatida da areia
  const sol = new THREE.DirectionalLight('#ffcf94', 3.4);
  sol.position.set(-7, 9, 4.5); sol.target.position.set(0, 0, 0); G.add(sol); G.add(sol.target);
  sol.castShadow = true; sol.shadow.mapSize.set(4096, 4096); sol.shadow.bias = -0.0004; sol.shadow.normalBias = 0.02;
  Object.assign(sol.shadow.camera, { left: -9, right: 9, top: 9, bottom: -9, near: 1, far: 30 }); sol.shadow.radius = 3;
  A.sol = sol;
  const hemi = new THREE.HemisphereLight('#a9b8d8', '#8a6440', 1.25); G.add(hemi); A.hemi = hemi;
  cena.fog = new THREE.Fog('#5a4636', 14, 34);
  cena.background = new THREE.Color('#3a2c22');

  // feixes de luz das janelas (planos aditivos cruzados)
  const ft = texFeixe();
  const matF = new THREE.MeshBasicMaterial({ map: ft, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, opacity: 0.32, toneMapped: false });
  for (const [x, z] of [[-RP * 0.62, RP * 0.4], [-RP * 0.7, -RP * 0.1]]) {
    const dir = new THREE.Vector3(-x * 0.75, -9, -z * 0.75), L = dir.length();
    for (let k = 0; k < 2; k++) {
      const f = new THREE.Mesh(new THREE.PlaneGeometry(1.8, L), matF); f.position.set(x + dir.x / 2, 9.2 + dir.y / 2, z + dir.z / 2);
      f.quaternion.setFromUnitVectors(new THREE.Vector3(0, -1, 0), dir.clone().normalize()); f.rotateY(k * Math.PI / 2); f.renderOrder = 5; G.add(f); A.feixes.push(f);
    }
  }
  // poeira no ar
  const n = 700, pos = new Float32Array(n * 3), r = rnd(77);
  for (let i = 0; i < n; i++) { const a = r() * TAU, d = Math.sqrt(r()) * 8; pos[i * 3] = Math.sin(a) * d; pos[i * 3 + 1] = 0.3 + r() * 6; pos[i * 3 + 2] = Math.cos(a) * d; }
  const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const sp = canvasTex(32, 32, (x) => { const g = x.createRadialGradient(16, 16, 0, 16, 16, 16); g.addColorStop(0, 'rgba(255,235,200,1)'); g.addColorStop(1, 'rgba(255,235,200,0)'); x.fillStyle = g; x.fillRect(0, 0, 32, 32); });
  A.poeira = new THREE.Points(pg, new THREE.PointsMaterial({ map: sp, size: 0.035, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0.7, toneMapped: false }));
  A.poeiraBase = pos.slice(); G.add(A.poeira);

  A.atualizar = (t) => {
    const p = A.poeira.geometry.attributes.position;
    for (let i = 0; i < n; i++) { p.array[i * 3] = A.poeiraBase[i * 3] + Math.sin(t * 0.3 + i) * 0.15; p.array[i * 3 + 1] = A.poeiraBase[i * 3 + 1] + Math.sin(t * 0.2 + i * 1.7) * 0.2; }
    p.needsUpdate = true;
    A.velas.forEach((v, i) => { v.scale.y = 1.5 + Math.sin(t * 13 + i * 2.3) * 0.25; });
  };
  return A;
}
