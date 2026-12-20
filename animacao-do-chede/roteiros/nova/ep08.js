// VALDOR · Parte 8 — "Adaga Eclipse". Planos do roteiro roteiros/nova/ep08.json (o eclipse apaga a arena, a fera enxerga no escuro).
// Técnicas da referência (referencias/analise-referencia-rpg.md): quadro de impacto, rastro/fantasmas, lembrança em sépia, cartão de ciência.
// Ajudantes herdados da Parte 4.
// Ajudantes copiados da Parte 3 (cena 3D com personagens dentro, cartas de loot, efeitos de luta).
(function () {
  const W = 1080, H = 1920, TAU = Math.PI * 2;
  const AMARELO = '#EBC25A', ROXO = '155,92,255';
  const DAVIJ = { fabrica: 'criarDaviJogo', registroPoses: 'DAVI_JOGO_POSES' };
  const DAVIL = { fabrica: 'criarDaviLuvas', registroPoses: 'DAVI_JOGO_POSES' };
  const TEOJ = { fabrica: 'criarTeoJogo', registroPoses: 'POSES_PADRAO' };
  const FERA = (e) => ({ fabrica: 'criarTeoFera', opcoes: { estagio: e }, registroPoses: 'TEO_FERA_POSES' });
  const LOBO = { fabrica: 'criarTeoLobisomem', registroPoses: 'TEO_LOBISOMEM_POSES' };
  const LADRAO = (v) => ({ fabrica: 'criarLadrao', opcoes: { variante: v }, registroPoses: 'LADRAO_POSES' });
  const LIDER = { fabrica: 'criarLadrao', opcoes: { lider: true, estilo: 'C' }, registroPoses: 'LADRAO_POSES' };
  window.criarTeoFerro = (o = {}, v = 'frente') => window.equipar(window.criarTeo({ ...window.TEO_JOGO_OPCOES, ...o }, v), { ...window.TEO_JOGO_EQUIP, escudo: { ...(window.TEO_JOGO_EQUIP.escudo || {}), cor: 'prata', borda: 'carvao' } });
  const TEOF = { fabrica: 'criarTeoFerro', registroPoses: 'POSES_PADRAO' };
  const LUZ_CAMPO = { lado: 1, forca: 0.9, cor: 'rgb(255,200,130)', sombra: 0.75 };
  const LUZ_LUA = { lado: -1, forca: 0.85, cor: 'rgb(150,185,255)', sombra: 1 };
  const V = () => Valdor3D;
  const alturaH = (item, vista = 'frente') => window[item.fabrica](item.opcoes || {}, vista).alturaEmH;
  const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const chave = (T, lista) => { if (T <= lista[0][0]) return lista[0][1]; for (let i = 0; i < lista.length - 1; i++) { const [t0, v0] = lista[i], [t1, v1] = lista[i + 1]; if (T <= t1) { const k0 = (T - t0) / (t1 - t0), k = k0 * k0 * (3 - 2 * k0); return v0 + (v1 - v0) * k; } } return lista[lista.length - 1][1]; };
  const remap = (u0, mapa) => { for (let k = 0; k < mapa.length - 1; k++) { const [a, va] = mapa[k], [b, vb] = mapa[k + 1]; if (u0 <= b) return va + ((vb - va) * (u0 - a)) / (b - a); } return mapa[mapa.length - 1][1]; };
  const soco = (k, f = 0.14) => (k < 0 ? 1 : 1 + f * Math.exp(-k * 7) * Math.min(1, k / 0.04));
  function zoomEm(ctx, x, y, k, fn) { ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.translate(-x, -y); fn(); ctx.restore(); }
  function close(api, item, cx, cy, Hpx, o = {}) { const A = alturaH(item, item.vista || 'frente'); return api.personagem(item, cx, cy - 0.47 * Hpx + A * Hpx, A * Hpx, o); }
  // mão do personagem (tela) → mundo 3D, para a magia acontecer dentro do cenário
  const maoMundo = (cam, rig, parte, X, Z) => { if (!rig || !rig.pontoMundo) return null; const m = rig.pontoMundo(parte, [0, 0.28]); return Valdor3D.paraMundo(cam, m.x, m.y, cam.p(X, 0, Z).dz); };
  const orbe = (p, k, cor) => (p ? { tipo: 'orbe', x: p.x, y: p.y, z: p.z, k, cor } : null);
  // expressão com ajuste (olhar para um lado, etc.)
  const expr = (nome, extra = {}) => ({ ...window.EXPRESSOES_PADRAO[nome], ...extra });
  function emOrdem(cam, lista) { const dist = (X, Z) => (X - cam.x) ** 2 + (Z - cam.z) ** 2; lista.slice().sort((a, b) => dist(b[0], b[1]) - dist(a[0], a[1])).forEach((it) => it[2]()); }

  // ---------- fundos ----------
  function campoDia(ctx, api, camOpts, o = {}) {
    const cam = api.camera({ f: 1150, x: 0, y: 1.45, z: 0, cy: 860, nevoa: Valdor3D.nevoa(0, true), ...camOpts });
    if (o.desfoque) { const c = api.camada(); Valdor3D.desenhar(c.getContext('2d'), cam, { t: api.t, dia: true }); api.desfocar(c, o.desfoque); }
    else Valdor3D.desenhar(ctx, cam, { t: api.t, dia: true });
    return cam;
  }
  // cena de noite com cada personagem numa camada (tom de noite + cor extra), efeitos de câmera no fim
  // cena 3D com personagens 2D DENTRO do cenário: cada personagem posicionado (personagem3d ou e.pos) vira uma placa
  // em pé no 3D (a grama da frente passa na frente das pernas e a luz projeta a sombra). Closes em tela ficam por cima.
  function noite(ctx, api, cam, entradas, o = {}) {
    cam.__ctx = ctx;
    const n = o.noite === undefined ? 1 : o.noite, dia = !!o.dia, camadas = [], res = [], figuras = [];
    const p3 = api.personagem3d; let reg = null;
    api.personagem3d = (c, item, X, Z, alt, op = {}) => { reg = { X, Z, y: op.y || 0, alt }; return p3(c, item, X, Z, alt, op); };
    window.SEM_SOMBRA_CHAO = true;
    for (const e of entradas) {
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, W, H); ctx.restore();
      reg = null; res.push(e.f());
      const L = api.camada(), g = L.getContext('2d'); g.drawImage(ctx.canvas, 0, 0); g.globalCompositeOperation = 'source-atop';
      if (!dia) { g.fillStyle = `rgba(22,36,100,${0.26 * n})`; g.fillRect(0, 0, W, H); }
      if (e.cor) { g.fillStyle = e.cor; g.fillRect(0, 0, W, H); }
      const alfa = e.alfa === undefined ? 1 : e.alfa, pos = reg || (e.pos ? { X: e.pos[0], Z: e.pos[1], y: 0, alt: e.alt || 1.2 } : null);
      if (pos && !o.desfoque && !e.plano) {
        const q = cam.p(pos.X, pos.y, pos.Z), hp = pos.alt * q.s;
        const x0 = Math.max(0, Math.floor(q.x - 0.95 * hp)), x1 = Math.min(W, Math.ceil(q.x + 0.95 * hp)), y0 = Math.max(0, Math.floor(q.y - 1.75 * hp)), y1 = Math.min(H, Math.ceil(q.y + 0.12 * hp));
        if (q.dz > 0.6 && x1 > x0 + 2 && y1 > y0 + 2) {
          const C = document.createElement('canvas'); C.width = x1 - x0; C.height = y1 - y0; const gc = C.getContext('2d'); gc.globalAlpha = alfa; gc.drawImage(L, x0, y0, C.width, C.height, 0, 0, C.width, C.height);
          figuras.push({ canvas: C, x0, y0, w: C.width, h: C.height, dz: q.dz, X: pos.X, Z: pos.Z, y: pos.y, alt: pos.alt });
          continue;
        }
      }
      camadas.push([L, alfa]);
    }
    api.personagem3d = p3;
    // efeitos no chão (círculo mágico, anel): numa placa logo atrás de quem está em cima, para o personagem ficar por cima
    if (o.chao && o.chaoEm) {
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, W, H); ctx.restore();
      o.chao(res); const C = document.createElement('canvas'); C.width = W; C.height = H; C.getContext('2d').drawImage(ctx.canvas, 0, 0);
      figuras.push({ canvas: C, x0: 0, y0: 0, w: W, h: H, dz: cam.p(o.chaoEm[0], 0, o.chaoEm[1]).dz + 0.5, sombra: false });
    }
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H); ctx.restore();
    const tc = o.t === undefined ? api.t : o.t;
    // perto: o que fica a menos disso (m) da câmera vai para o primeiro plano, na frente dos personagens (desfocado)
    let perto = o.forca === 0 ? 0 : o.perto === undefined ? 1.2 : o.perto; let luzes = o.luzes;
    for (const f of figuras) if (f.sombra !== false) perto = Math.min(perto, f.dz - 0.3);
    if (perto < 0.3) perto = 0;
    // foco logo atrás de quem está mais longe; o fundo além disso sai desfocado
    const dzs = figuras.filter((f) => f.sombra !== false).map((f) => f.dz), foco = dzs.length ? Math.max(...dzs) + (o.folgaFoco || 3) : 0;
    const magias = o.magias ? o.magias(res).filter(Boolean) : [];
    const fx = o.fx3d ? o.fx3d(res).filter(Boolean) : []; if (fx.some((g) => g.luz)) luzes = [...(luzes || []), ...fx.filter((g) => g.luz).map((g) => g.luz)];
    const op = { t: tc, noite: n, dia, perto, luzes, figuras, foco, bokeh: o.bokeh === undefined ? 5 : o.bokeh, magias, fx, borda: o.borda, ...(o.cena || {}) };
    if (o.desfoque) { const F = api.camada(); V().desenhar(F.getContext('2d'), cam, op); api.desfocar(F, o.desfoque); } else V().desenhar(ctx, cam, op);
    if (o.chao && !o.chaoEm) o.chao(res);
    // efeitos NO CHÃO (rachadura, onda de choque, poeira): camada própria, com a silhueta de cada personagem recortada — ficam sempre por baixo deles
    if (o.noChao) { const G = api.camada(), g = G.getContext('2d'); o.noChao(g, res); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'destination-out';
      for (const f of figuras) if (f.sombra !== false) g.drawImage(f.canvas, f.x0, f.y0); g.restore(); ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(G, 0, 0); ctx.restore(); }
    for (const [L, a] of camadas) { ctx.save(); ctx.globalAlpha = a; ctx.drawImage(L, 0, 0); ctx.restore(); }
    window.SEM_SOMBRA_CHAO = false;
    if (o.depois) o.depois(res);
    V().frente(ctx, cam, { t: tc, noite: n, dia, forca: o.forca === undefined ? 0.5 : o.forca, perto, luzes, magias, borda: o.borda, ...(o.cena || {}) });
    if (o.fx) camFx(ctx, api, o.fx);
    if (o.fim) o.fim(res);
    return res;
  }
  function camFx(ctx, api, fx) {
    const zoom = fx.zoom || 1, rolo = fx.rolo || 0, [bx, by] = fx.borrao || [0, 0], cx = fx.cx || W / 2, cy = fx.cy || H / 2;
    if (zoom === 1 && !rolo && !bx && !by) return;
    const L = api.camada(); L.getContext('2d').drawImage(ctx.canvas, 0, 0);
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
    const m = 1 + Math.abs(rolo) * 1.1 + (Math.abs(bx) + Math.abs(by)) / W;
    ctx.translate(cx, cy); ctx.rotate(rolo); ctx.scale(zoom * m, zoom * m); ctx.translate(-cx, -cy);
    const nn = bx || by ? 6 : 1;
    for (let i = 0; i < nn; i++) { const k = nn === 1 ? 0 : i / (nn - 1) - 0.5; ctx.globalAlpha = i === 0 ? 1 : 1 / (i + 1); ctx.drawImage(L, k * bx, k * by); }
    ctx.restore();
  }
  const camNoite = (api, o) => api.camera({ f: 1150, x: 0, y: 1.45, z: 0, cy: 860, nevoa: V().nevoa(o.noite === undefined ? 1 : o.noite), ...o });

  // ---------- peças desta parte ----------
  // carta de loot (vidro) com ícone, raridade e preço
  const RAR = { comum: ['#C9CED8', '200,206,216', 'COMUM'], raro: ['#5AB4FF', '90,180,255', 'RARO'], epico: ['#B07CFF', '176,124,255', 'ÉPICO'] };
  function icone(ctx, tipo, s, t) {
    ctx.save(); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    if (tipo === 'couro') { ctx.fillStyle = '#9A6A42'; ctx.strokeStyle = '#4A2E1C'; ctx.lineWidth = s * 0.05; ctx.beginPath(); ctx.moveTo(-s * 0.4, -s * 0.3); ctx.quadraticCurveTo(-s * 0.1, -s * 0.45, s * 0.15, -s * 0.32); ctx.quadraticCurveTo(s * 0.45, -s * 0.38, s * 0.4, -s * 0.05); ctx.quadraticCurveTo(s * 0.5, s * 0.25, s * 0.3, s * 0.38); ctx.quadraticCurveTo(0, s * 0.3, -s * 0.3, s * 0.4); ctx.quadraticCurveTo(-s * 0.5, s * 0.1, -s * 0.4, -s * 0.3); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.strokeStyle = 'rgba(255,220,180,0.5)'; ctx.beginPath(); ctx.moveTo(-s * 0.2, -s * 0.1); ctx.quadraticCurveTo(0, 0, s * 0.2, -s * 0.12); ctx.stroke(); }
    if (tipo === 'pocao') { ctx.fillStyle = 'rgba(220,240,255,0.35)'; ctx.strokeStyle = '#E8F4FF'; ctx.lineWidth = s * 0.04; ctx.beginPath(); ctx.arc(0, s * 0.1, s * 0.3, 0, TAU); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#E8344E'; ctx.beginPath(); ctx.arc(0, s * 0.12, s * 0.26, 0.1, Math.PI - 0.1); ctx.fill(); ctx.fillStyle = '#8A5A3A'; ctx.fillRect(-s * 0.08, -s * 0.38, s * 0.16, s * 0.14); ctx.strokeRect(-s * 0.1, -s * 0.24, s * 0.2, s * 0.08); ctx.fillStyle = 'rgba(255,255,255,0.7)'; ctx.beginPath(); ctx.ellipse(-s * 0.1, -s * 0.02, s * 0.05, s * 0.09, 0.4, 0, TAU); ctx.fill(); }
    if (tipo === 'anel') Valdor.anelRaro(ctx, 0, 0, s * 0.9, t);
    if (tipo === 'luvas') { for (const sd of [-1, 1]) { ctx.save(); ctx.translate(sd * s * 0.17, 0); ctx.rotate(sd * 0.15); ctx.fillStyle = '#2E4A8A'; ctx.strokeStyle = '#13213F'; ctx.lineWidth = s * 0.035; ctx.beginPath(); ctx.roundRect(-s * 0.15, -s * 0.1, s * 0.3, s * 0.42, s * 0.08); ctx.fill(); ctx.stroke(); for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.roundRect(-s * 0.15 + i * s * 0.077, -s * 0.34, s * 0.07, s * 0.26, s * 0.035); ctx.fill(); ctx.stroke(); } ctx.fillStyle = '#C9A24A'; ctx.fillRect(-s * 0.15, s * 0.22, s * 0.3, s * 0.06); ctx.restore(); } Valdor.brilhoRadial(ctx, 0, 0, s * 0.6, '120,200,255', 0.4 + 0.2 * Math.sin(t * 5)); }
    ctx.restore();
  }
  function cartaLoot(ctx, x, y, s, item, k, t, o = {}) {
    if (k <= 0) return;
    const [cor, rgb, rot] = RAR[item.rar], w = s, h = s * 1.4;
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate(o.giro || 0);
    Valdor.brilhoRadial(ctx, 0, 0, s * 0.95, rgb, 0.45);
    ctx.fillStyle = 'rgba(16,20,40,0.72)'; ctx.strokeStyle = cor; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 26); ctx.fill(); ctx.stroke();
    const g = ctx.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); g.addColorStop(0, 'rgba(255,255,255,0.18)'); g.addColorStop(0.4, 'rgba(255,255,255,0.02)'); g.addColorStop(1, 'rgba(255,255,255,0.08)'); ctx.fillStyle = g; ctx.fill();
    ctx.save(); ctx.translate(0, -h * 0.13); icone(ctx, item.icone, s * 0.62, t); ctx.restore();
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.font = `900 ${s * 0.085}px Inter`; ctx.fillStyle = '#FFFFFF'; ctx.fillText(item.nome, 0, h * 0.2);
    ctx.font = `800 ${s * 0.07}px Inter`; ctx.fillStyle = cor; ctx.fillText(rot, 0, h * 0.28);
    ctx.fillStyle = 'rgba(0,0,0,0.5)'; ctx.beginPath(); ctx.roundRect(-w * 0.36, h * 0.33, w * 0.72, h * 0.11, h * 0.05); ctx.fill();
    ctx.font = `900 ${s * 0.1}px Inter`; ctx.fillStyle = '#9BF0A8'; ctx.fillText(item.preco, 0, h * 0.385);
    if (o.selo) { ctx.save(); ctx.translate(w * 0.36, -h * 0.44); ctx.rotate(0.2); ctx.fillStyle = o.selo === 'EQUIPAR' ? '#2FA84A' : '#D9A21A'; ctx.beginPath(); ctx.roundRect(-s * 0.28, -s * 0.07, s * 0.56, s * 0.14, s * 0.07); ctx.fill(); ctx.font = `900 ${s * 0.075}px Inter`; ctx.fillStyle = '#FFFFFF'; ctx.fillText(o.selo, 0, 2); ctx.restore(); }
    ctx.restore();
  }
  const LOOTS = [
    { nome: 'Couro de lobo', rar: 'comum', preco: 'R$ 0,18', icone: 'couro' },
    { nome: 'Poção de vida', rar: 'comum', preco: 'R$ 1,50', icone: 'pocao' },
    { nome: 'Anel de faísca', rar: 'raro', preco: 'R$ 60', icone: 'anel' },
    { nome: 'Luvas do conjurador', rar: 'raro', preco: 'R$ 95', icone: 'luvas' },
  ];
  // seta verde de atributo subindo
  function setaAtributo(ctx, x, y, txt, k) {
    if (k <= 0) return;
    const sobe = (1 - Math.pow(1 - cl(k), 3)) * 60, al = k > 1.2 ? 1 - cl((k - 1.2) / 0.4) : 1;
    ctx.save(); ctx.globalAlpha = al; ctx.translate(x, y - sobe);
    ctx.fillStyle = '#4CFF7A'; ctx.strokeStyle = '#0E3A1A'; ctx.lineWidth = 6; ctx.lineJoin = 'round';
    ctx.beginPath(); ctx.moveTo(0, -46); ctx.lineTo(34, -8); ctx.lineTo(12, -8); ctx.lineTo(12, 30); ctx.lineTo(-12, 30); ctx.lineTo(-12, -8); ctx.lineTo(-34, -8); ctx.closePath(); ctx.stroke(); ctx.fill();
    ctx.font = '900 54px Inter'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.lineWidth = 10; ctx.strokeText(txt, 46, -4); ctx.fillText(txt, 46, -4);
    ctx.restore();
  }
  // neurônio e mielina (raio-X): k1 = capa de mielina 0..1, sinal = posição do pulso 0..1
  function neuronio(ctx, x0, x1, y, mielina, sinal, t) {
    ctx.save(); ctx.lineCap = 'round';
    const corpo = (x, r) => { ctx.fillStyle = 'rgba(120,230,255,0.25)'; ctx.beginPath(); ctx.arc(x, y, r * 1.6, 0, TAU); ctx.fill(); ctx.fillStyle = '#7FE6FF'; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill(); ctx.strokeStyle = '#7FE6FF'; ctx.lineWidth = 6; for (let i = 0; i < 6; i++) { const a = i * 1.05 + 0.3; ctx.beginPath(); ctx.moveTo(x + Math.cos(a) * r, y + Math.sin(a) * r); ctx.quadraticCurveTo(x + Math.cos(a + 0.3) * r * 2, y + Math.sin(a + 0.3) * r * 2, x + Math.cos(a) * r * 2.8, y + Math.sin(a) * r * 2.8); ctx.stroke(); } };
    ctx.strokeStyle = 'rgba(127,230,255,0.85)'; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x1, y); ctx.stroke();
    // capas de mielina (segmentos brancos que vão envolvendo)
    const n = 6, passo = (x1 - x0 - 120) / n;
    for (let i = 0; i < n; i++) { const kk = cl(mielina * n - i); if (kk <= 0) continue; const cx = x0 + 70 + i * passo + passo / 2, w = (passo - 26) * kk; ctx.fillStyle = 'rgba(240,250,255,0.92)'; ctx.strokeStyle = '#7FE6FF'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(cx - w / 2, y - 26, w, 52, 26); ctx.fill(); ctx.stroke(); }
    corpo(x0, 46); corpo(x1, 30);
    // pulso elétrico
    if (sinal >= 0 && sinal <= 1) { const px = x0 + (x1 - x0) * sinal; Valdor.brilhoRadial(ctx, px, y, 90, '255,240,120', 1); ctx.fillStyle = '#FFFBE0'; ctx.beginPath(); ctx.arc(px, y, 16, 0, TAU); ctx.fill(); }
    ctx.restore();
  }
  // olho em corte (raio-X): luz entra, bate no tapetum lucidum e volta
  function olhoCorte(ctx, cx, cy, R, k, t) {
    ctx.save(); ctx.lineCap = 'round';
    ctx.fillStyle = 'rgba(120,230,255,0.12)'; ctx.strokeStyle = '#7FE6FF'; ctx.lineWidth = 8; ctx.beginPath(); ctx.arc(cx, cy, R, 0, TAU); ctx.fill(); ctx.stroke();
    // córnea e cristalino (lado esquerdo = frente do olho)
    ctx.beginPath(); ctx.arc(cx - R * 0.95, cy, R * 0.42, -1.2, 1.2); ctx.stroke();
    ctx.fillStyle = 'rgba(200,245,255,0.5)'; ctx.beginPath(); ctx.ellipse(cx - R * 0.62, cy, R * 0.14, R * 0.3, 0, 0, TAU); ctx.fill(); ctx.stroke();
    // retina + tapetum (fundo do olho, lado direito), espelho dourado
    ctx.strokeStyle = '#FF9AB0'; ctx.lineWidth = 10; ctx.beginPath(); ctx.arc(cx, cy, R * 0.9, -0.9, 0.9); ctx.stroke();
    const g = ctx.createLinearGradient(cx + R * 0.7, cy - R, cx + R, cy + R); g.addColorStop(0, '#FFE680'); g.addColorStop(0.5, '#7BFFD8'); g.addColorStop(1, '#FFD24A');
    ctx.strokeStyle = g; ctx.lineWidth = 16; ctx.beginPath(); ctx.arc(cx, cy, R * 0.97, -0.7, 0.7); ctx.stroke();
    // raio de luz: entra, cruza, bate no espelho e volta
    const ida = cl(k * 2), volta = cl(k * 2 - 1);
    const A = [cx - R * 2.2, cy - R * 0.35], B = [cx + R * 0.94, cy + R * 0.06], C = [cx - R * 2.2, cy + R * 0.42];
    ctx.lineWidth = 12; ctx.strokeStyle = 'rgba(255,240,150,0.9)'; ctx.shadowColor = 'rgba(255,240,150,0.9)'; ctx.shadowBlur = 20;
    if (ida > 0) { ctx.beginPath(); ctx.moveTo(...A); ctx.lineTo(A[0] + (B[0] - A[0]) * ida, A[1] + (B[1] - A[1]) * ida); ctx.stroke(); }
    if (volta > 0) { ctx.strokeStyle = 'rgba(255,214,90,0.95)'; ctx.beginPath(); ctx.moveTo(...B); ctx.lineTo(B[0] + (C[0] - B[0]) * volta, B[1] + (C[1] - B[1]) * volta); ctx.stroke(); Valdor.brilhoRadial(ctx, B[0], B[1], 120, '255,230,120', 0.9); }
    ctx.restore();
  }
  // corrente brilhando entre dois pontos (caída)
  // corrente de verdade: elos de aço encaixados (um de frente, um de lado) seguindo a curva, com brilho mágico fraco
  function corrente(ctx, a, b, t, k = 1, tam = 15) {
    if (k <= 0) return;
    const L0 = Math.hypot(b[0] - a[0], b[1] - a[1]), cai = L0 * 0.16;
    const P = (s) => [a[0] + (b[0] - a[0]) * s + Math.sin(t * 3 + s * 7) * 2.5, a[1] + (b[1] - a[1]) * s + Math.sin(s * Math.PI) * cai + Math.sin(t * 2.2 + s * 5) * 3];
    const amostras = []; for (let i = 0; i <= 80; i++) amostras.push(P(i / 80));
    ctx.save(); ctx.globalAlpha = k; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.strokeStyle = 'rgba(140,170,255,0.18)'; ctx.lineWidth = tam * 2.4; ctx.beginPath(); amostras.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke();
    const passo = tam * 1.25; let acc = 0, prox = 0, idx = 0;
    for (let i = 1; i < amostras.length; i++) {
      const [x0, y0] = amostras[i - 1], [x1, y1] = amostras[i], seg = Math.hypot(x1 - x0, y1 - y0), ang = Math.atan2(y1 - y0, x1 - x0);
      while (prox <= acc + seg) {
        const f = (prox - acc) / seg, x = x0 + (x1 - x0) * f, y = y0 + (y1 - y0) * f;
        ctx.save(); ctx.translate(x, y); ctx.rotate(ang);
        if (idx % 2 === 0) {
          ctx.strokeStyle = '#141826'; ctx.lineWidth = tam * 0.5; ctx.beginPath(); ctx.ellipse(0, 0, tam * 0.85, tam * 0.48, 0, 0, TAU); ctx.stroke();
          const g = ctx.createLinearGradient(0, -tam * 0.5, 0, tam * 0.5); g.addColorStop(0, '#F2F5FF'); g.addColorStop(0.45, '#9AA6C4'); g.addColorStop(1, '#4A5470');
          ctx.strokeStyle = g; ctx.lineWidth = tam * 0.28; ctx.beginPath(); ctx.ellipse(0, 0, tam * 0.85, tam * 0.48, 0, 0, TAU); ctx.stroke();
          ctx.strokeStyle = 'rgba(255,255,255,0.85)'; ctx.lineWidth = tam * 0.08; ctx.beginPath(); ctx.ellipse(0, 0, tam * 0.85, tam * 0.48, 0, Math.PI * 1.15, Math.PI * 1.7); ctx.stroke();
        } else {
          ctx.fillStyle = '#141826'; ctx.beginPath(); ctx.roundRect(-tam * 0.95, -tam * 0.2, tam * 1.9, tam * 0.4, tam * 0.2); ctx.fill();
          const g = ctx.createLinearGradient(0, -tam * 0.14, 0, tam * 0.14); g.addColorStop(0, '#E8EDFF'); g.addColorStop(1, '#5A6684');
          ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(-tam * 0.85, -tam * 0.11, tam * 1.7, tam * 0.22, tam * 0.11); ctx.fill();
        }
        ctx.restore(); prox += passo; idx++;
      }
      acc += seg;
    }
    for (let i = 0; i < 3; i++) { const [x, y] = P(((t * 0.35 + i / 3) % 1)); Valdor.brilhoRadial(ctx, x, y, tam * 2.2, '170,190,255', 0.5); }
    ctx.restore();
  }
  function tituloMetal(ctx, txt, x, y, tam, cores) {
    ctx.save(); ctx.font = `900 ${tam}px Inter`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    let k = 1; while (ctx.measureText(txt).width * k > 980) k -= 0.02;
    ctx.translate(x, y); ctx.scale(k, 1); ctx.shadowColor = 'rgba(255,170,60,0.9)'; ctx.shadowBlur = 30; ctx.lineJoin = 'round'; ctx.strokeStyle = '#1A0B10'; ctx.lineWidth = tam * 0.16; ctx.strokeText(txt, 0, 0); ctx.shadowBlur = 0;
    const g = ctx.createLinearGradient(0, -tam * 0.5, 0, tam * 0.5); cores.forEach(([o, c]) => g.addColorStop(o, c)); ctx.fillStyle = g; ctx.fillText(txt, 0, 0); ctx.restore();
  }
  // ladrão com tocha na mão esquerda: desenha a tocha depois do corpo
  const tochaNaMao = (ctx, rig, t, seed, s = 0.5) => { if (rig && rig.pontoMundo) { const m = rig.pontoMundo('mao_e', [0, 0.2]); Noite.tocha(ctx, m.x, m.y, s * rig.escalaPx * 2.2, t, { seed }); } };
  const ALUGUEL_META = 1200;
  const reaisTxt = (v) => 'R$ ' + v.toFixed(2).replace('.', ',') + ' / 1.200';
  const OURO = [[0, '#FFF2B0'], [0.45, '#FFC83D'], [0.55, '#D98A12'], [1, '#FFD45E']];
  // ================= Parte 3: peças novas =================
  const DAVIA = { fabrica: 'criarDaviArcano', registroPoses: 'DAVI_JOGO_POSES' };
  const TEOG = { fabrica: 'criarTeoRoupa', opcoes: { estilo: 'B' }, registroPoses: 'POSES_PADRAO' };
  const LIDERM = { fabrica: 'criarLadrao', opcoes: { lider: true, estilo: 'C', semEspada: true, espadaNaMao: true }, registroPoses: 'LADRAO_POSES' };
  const VERMELHO = '255,70,60', LARANJA = '255,170,80', AZUL = '130,200,255';
  const LUZ_RUBRA = { lado: 1, forca: 0.6, cor: 'rgb(255,110,80)', sombra: 1 };
  const espada = (api, ang, brilho = 1) => { window.ESPADA_MAO = { t: api.t, ang, brilho }; };
  const mix = (a, b, k) => a + (b - a) * k;
  const rnd = (s) => { let x = Math.sin(s * 127.1) * 43758.5453; return x - Math.floor(x); };
  // flash branco de impacto (um quadro)
  const flash = (ctx, k, a = 0.85) => { if (k < 0 || k > 0.08) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(255,255,255,${a * (1 - k / 0.08)})`; ctx.fillRect(0, 0, W, H); ctx.restore(); };
  // fio de vida: partículas vermelhas indo do ferido para a espada
  function drenoVida(ctx, a, b, t, k = 1, n = 26) {
    if (k <= 0) return;
    ctx.save(); ctx.globalCompositeOperation = 'screen';
    const cx = (a[0] + b[0]) / 2 + (b[1] - a[1]) * 0.25, cy = (a[1] + b[1]) / 2 - Math.abs(b[0] - a[0]) * 0.35 - 60;
    for (let i = 0; i < n; i++) {
      const s = ((t * 0.9 + i / n) % 1), x = (1 - s) * (1 - s) * a[0] + 2 * (1 - s) * s * cx + s * s * b[0] + Math.sin(t * 7 + i) * 8, y = (1 - s) * (1 - s) * a[1] + 2 * (1 - s) * s * cy + s * s * b[1] + Math.cos(t * 6 + i) * 8;
      const r = (6 + 8 * Math.sin(Math.PI * s)) * k;
      const g = ctx.createRadialGradient(x, y, 0, x, y, r * 3); g.addColorStop(0, `rgba(255,220,210,${0.95 * k})`); g.addColorStop(0.3, `rgba(${VERMELHO},${0.7 * k})`); g.addColorStop(1, `rgba(${VERMELHO},0)`);
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r * 3, 0, TAU); ctx.fill();
    }
    ctx.restore();
  }
  // lascas/pedrinhas/tijolos voando a partir de um ponto do mundo (física simples, projetada na câmera)
  function destrocos(ctx, cam, X, Y, Z, u, o = {}) {
    if (u < 0) return;
    const n = o.n || 18, cor = o.cor || '#8C8A92', tam = o.tam || 0.08, forca = o.forca || 3, seed = o.seed || 1;
    for (let i = 0; i < n; i++) {
      const a = rnd(seed + i) * TAU, v = forca * (0.4 + rnd(seed + i * 3) * 0.8), up = forca * (0.5 + rnd(seed + i * 7));
      let x = X + Math.cos(a) * v * u * (o.dirX === undefined ? 1 : 0.4) + (o.dirX || 0) * v * u, z = Z + Math.sin(a) * v * u * 0.6 + (o.dirZ || 0) * v * u, y = Y + up * u - 4.9 * u * u;
      if (y < 0) { y = Math.abs(Math.sin(u * 6 + i)) * 0.05; }
      const q = cam.p(x, y, z); if (q.dz < 0.4) continue;
      const s = Math.max(2, tam * (0.6 + rnd(seed + i * 11)) * q.s);
      ctx.save(); ctx.translate(q.x, q.y); ctx.rotate(u * (6 + i) + i);
      ctx.fillStyle = o.cores ? o.cores[i % o.cores.length] : cor; ctx.strokeStyle = 'rgba(0,0,0,0.45)'; ctx.lineWidth = Math.max(1, s * 0.12);
      if (o.tipo === 'tijolo') { ctx.beginPath(); ctx.roundRect(-s, -s * 0.5, s * 2, s, s * 0.15); ctx.fill(); ctx.stroke(); }
      else if (o.tipo === 'grama') { ctx.strokeStyle = o.cores ? o.cores[i % 2] : '#5FA040'; ctx.lineWidth = Math.max(2, s * 0.25); ctx.beginPath(); ctx.moveTo(-s, 0); ctx.quadraticCurveTo(0, -s * 0.4, s * 1.2, 0); ctx.stroke(); }
      else { ctx.beginPath(); ctx.moveTo(-s, -s * 0.3); ctx.lineTo(s * 0.4, -s); ctx.lineTo(s, s * 0.2); ctx.lineTo(-s * 0.2, s * 0.8); ctx.closePath(); ctx.fill(); ctx.stroke(); }
      ctx.restore();
    }
  }
  // rachadura em estrela no chão (decal na perspectiva)
  function rachadura(ctx, cam, X, Z, R, k, seed = 1) {
    if (k <= 0) return;
    ctx.save(); ctx.lineCap = 'round';
    for (let i = 0; i < 9; i++) {
      const a = (i / 9) * TAU + rnd(seed + i) * 0.5, L = R * (0.5 + rnd(seed + i * 5) * 0.6) * Math.min(1, k * 1.5);
      ctx.beginPath(); let px = X, pz = Z; const q0 = cam.p(px, 0.07, pz); ctx.moveTo(q0.x, q0.y);
      for (let j = 1; j <= 4; j++) { px = X + Math.cos(a + (rnd(seed + i + j) - 0.5) * 0.5) * L * j / 4; pz = Z + Math.sin(a + (rnd(seed + i * j) - 0.5) * 0.5) * L * j / 4; const q = cam.p(px, 0.07, pz); ctx.lineTo(q.x, q.y); }
      ctx.strokeStyle = 'rgba(15,10,12,0.85)'; ctx.lineWidth = Math.max(2, 0.03 * q0.s); ctx.stroke();
      ctx.strokeStyle = `rgba(255,120,70,${0.5 * Math.max(0, 1 - k * 0.5)})`; ctx.lineWidth = Math.max(1, 0.012 * q0.s); ctx.stroke();
    }
    ctx.restore();
  }
  // sulcos dos pés arrastando na terra
  function sulcos(ctx, cam, X0, Z0, X1, Z1, larg = 0.18) {
    ctx.save(); ctx.lineCap = 'round';
    for (const s of [-1, 1]) {
      const a = cam.p(X0 + s * larg, 0.02, Z0), b = cam.p(X1 + s * larg, 0.02, Z1); if (a.dz < 0.5 || b.dz < 0.5) continue;
      ctx.strokeStyle = 'rgba(30,20,14,0.75)'; ctx.lineWidth = Math.max(3, 0.09 * b.s); ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
      ctx.strokeStyle = 'rgba(160,120,80,0.45)'; ctx.lineWidth = Math.max(1, 0.025 * b.s); ctx.beginPath(); ctx.moveTo(a.x, a.y - 0.04 * a.s); ctx.lineTo(b.x, b.y - 0.04 * b.s); ctx.stroke();
    }
    ctx.restore();
  }
  // faca girando
  function faca(ctx, x, y, s, ang) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang);
    ctx.fillStyle = '#D8DEE8'; ctx.strokeStyle = '#2A2E38'; ctx.lineWidth = s * 0.05;
    ctx.beginPath(); ctx.moveTo(0, -s); ctx.quadraticCurveTo(s * 0.16, -s * 0.4, s * 0.1, 0); ctx.lineTo(-s * 0.1, 0); ctx.quadraticCurveTo(-s * 0.12, -s * 0.5, 0, -s); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#5A3A26'; ctx.beginPath(); ctx.roundRect(-s * 0.08, 0, s * 0.16, s * 0.45, s * 0.04); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#9AA0AA'; ctx.fillRect(-s * 0.2, -s * 0.04, s * 0.4, s * 0.08);
    ctx.restore();
  }
  // punho de luva segurando a faca: (x, y) = centro do punho, s = largura do punho em px, ang = direção da lâmina (0 = para cima)
  function punhoComFaca(ctx, x, y, s, ang, o = {}) {
    // braço preso num ponto fixo da tela (primeira pessoa: sempre vem do canto de baixo)
    if (o.ancora) { const [ax, ay] = o.ancora, dx = ax - x, dy = ay - y, L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L, w0 = 0.42 * s, w1 = 0.95 * s; const gm = ctx.createLinearGradient(x + nx * w0, y + ny * w0, x - nx * w0, y - ny * w0); gm.addColorStop(0, '#5A6B88'); gm.addColorStop(0.55, '#46566F'); gm.addColorStop(1, '#2F3B50'); ctx.save(); ctx.fillStyle = gm; ctx.beginPath(); ctx.moveTo(x + nx * w0, y + ny * w0); ctx.lineTo(ax + nx * w1, ay + ny * w1); ctx.lineTo(ax - nx * w1, ay - ny * w1); ctx.lineTo(x - nx * w0, y - ny * w0); ctx.closePath(); ctx.fill(); ctx.restore(); o = { ...o, manga: false }; }
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.lineJoin = 'round';
    const g0 = '#4B5D7A', gL = '#6A7FA0', gS = '#33415A', borda = '#1E2738';
    if (o.manga !== false) { const gm = ctx.createLinearGradient(-0.45 * s, 0, 0.45 * s, 0); gm.addColorStop(0, '#5A6B88'); gm.addColorStop(0.55, '#46566F'); gm.addColorStop(1, '#2F3B50'); ctx.fillStyle = gm; ctx.beginPath(); ctx.moveTo(-0.4 * s, 0.4 * s); ctx.lineTo(0.4 * s, 0.4 * s); ctx.lineTo(0.5 * s, 0.4 * s + (o.comp || 6) * s); ctx.lineTo(-0.5 * s, 0.4 * s + (o.comp || 6) * s); ctx.closePath(); ctx.fill(); }
    if (o.faca !== false) faca(ctx, 0.02 * s, -0.36 * s, 2.0 * s, 0);
    // palma (por cima do cabo)
    const gp = ctx.createLinearGradient(-0.5 * s, 0, 0.5 * s, 0); gp.addColorStop(0, gL); gp.addColorStop(0.5, g0); gp.addColorStop(1, gS);
    ctx.fillStyle = gp; ctx.strokeStyle = borda; ctx.lineWidth = 0.035 * s; ctx.beginPath(); ctx.roundRect(-0.46 * s, -0.42 * s, 0.92 * s, 0.86 * s, 0.24 * s); ctx.fill(); ctx.stroke();
    // quatro dedos dobrados enrolando o cabo (por cima dele)
    for (let i = 0; i < 4; i++) { const yy = -0.36 * s + i * 0.19 * s; const gd = ctx.createLinearGradient(0, yy, 0, yy + 0.18 * s); gd.addColorStop(0, gL); gd.addColorStop(1, gS); ctx.fillStyle = gd; ctx.beginPath(); ctx.roundRect(-0.5 * s, yy, 0.7 * s, 0.18 * s, 0.09 * s); ctx.fill(); ctx.stroke(); ctx.fillStyle = 'rgba(255,255,255,0.25)'; ctx.beginPath(); ctx.ellipse(-0.36 * s, yy + 0.05 * s, 0.07 * s, 0.03 * s, 0, 0, TAU); ctx.fill(); }
    // polegar fechando por cima dos dedos
    ctx.fillStyle = gp; ctx.beginPath(); ctx.moveTo(0.36 * s, -0.12 * s); ctx.quadraticCurveTo(0.52 * s, -0.44 * s, 0.12 * s, -0.46 * s); ctx.quadraticCurveTo(-0.16 * s, -0.47 * s, -0.2 * s, -0.36 * s); ctx.quadraticCurveTo(0.0 * s, -0.3 * s, 0.2 * s, -0.24 * s); ctx.closePath(); ctx.fill(); ctx.stroke();
    // punho dourado da luva
    const gc = ctx.createLinearGradient(-0.5 * s, 0, 0.5 * s, 0); gc.addColorStop(0, '#F2CF6A'); gc.addColorStop(0.5, '#D9A93A'); gc.addColorStop(1, '#9C7420');
    ctx.fillStyle = gc; ctx.beginPath(); ctx.moveTo(-0.44 * s, 0.3 * s); ctx.lineTo(0.44 * s, 0.3 * s); ctx.lineTo(0.52 * s, 0.62 * s); ctx.quadraticCurveTo(0, 0.68 * s, -0.52 * s, 0.62 * s); ctx.closePath(); ctx.fill(); ctx.stroke();
    if (o.runa !== false) { Valdor.brilhoRadial(ctx, 0, 0.0, 0.35 * s, '120,200,255', 0.6); }
    ctx.restore();
  }
  // vapor da respiração no frio
  function vapor(ctx, x, y, s, t) { for (let i = 0; i < 3; i++) { const f = (t * 1.2 + i / 3) % 1; Noite.fumaca(ctx, x + f * s * 0.8, y - f * s * 0.3, s * (0.25 + f * 0.4), f, { seed: 21 + i, cor: '220,228,245', n: 6, largura: 0.8, sobe: 0.2 }); } }
  // brasa/fagulhas subindo
  function brasas(ctx, x, y, w, t, k = 1, seed = 1) { ctx.save(); ctx.globalCompositeOperation = 'screen'; for (let i = 0; i < 14; i++) { const f = (t * (0.5 + rnd(seed + i) * 0.6) + rnd(seed + i * 3)) % 1, px = x + (rnd(seed + i * 5) - 0.5) * w + Math.sin(t * 3 + i) * 10, py = y - f * w * 1.2, r = 3 + rnd(i + seed) * 3; ctx.fillStyle = `rgba(255,${150 + 80 * rnd(i)},70,${k * (1 - f)})`; ctx.beginPath(); ctx.arc(px, py, r, 0, TAU); ctx.fill(); } ctx.restore(); }
  // corpo piscando em raio-X ao levar choque
  function raioXCorpo(ctx, rig, t, k) { if (!rig || !rig.pontoMundo || k <= 0) return; if (Math.sin(t * 60) < 0) return; const a = rig.pontoMundo('cabeca', [0, -0.3]), b = rig.pontoMundo('quadril', [0, 0.5]), h = Math.abs(b.y - a.y) * 1.25; ctx.save(); ctx.globalAlpha = 0.85 * k; Valdor.corpoRaio(ctx, (a.x + b.x) / 2, b.y + h * 0.3, h * 0.82, 0, {}); ctx.restore(); }
  // barra de vida grande no topo (herói à esquerda, inimigo à direita)
  function barras(ctx, api, teo, lider, o = {}) {
    Combate.hud(ctx, 40, 150, 'TÉO', 5, teo[0], teo[1], { max: 240, w: 300, corRetrato: '#B84A1E', alfa: o.alfa === undefined ? 1 : o.alfa, tremor: o.tremorT, t: api.t });
    Combate.hud(ctx, 590, 150, 'LÍDER', 15, lider[0], lider[1], { max: 300, w: 300, corRetrato: '#B02030', alfa: o.alfa === undefined ? 1 : o.alfa, inimigo: true, t: api.t });
  }
  const RARL = ['#FF5A4A', '255,90,74', 'LENDÁRIA'];
  function iconeNovo(ctx, tipo, s, t) {
    ctx.save(); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    if (tipo === 'moedas') { ctx.fillStyle = '#8A5A36'; ctx.strokeStyle = '#3A2414'; ctx.lineWidth = s * 0.04; ctx.beginPath(); ctx.moveTo(-s * 0.32, s * 0.38); ctx.quadraticCurveTo(-s * 0.42, -s * 0.05, -s * 0.12, -s * 0.18); ctx.lineTo(s * 0.12, -s * 0.18); ctx.quadraticCurveTo(s * 0.42, -s * 0.05, s * 0.32, s * 0.38); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.strokeStyle = '#D9A93A'; ctx.beginPath(); ctx.moveTo(-s * 0.14, -s * 0.2); ctx.lineTo(s * 0.14, -s * 0.2); ctx.stroke(); for (let i = 0; i < 3; i++) Valdor.moeda(ctx, -s * 0.15 + i * s * 0.15, -s * 0.3 - i * s * 0.04, s * 0.11, t * 3 + i); }
    if (tipo === 'pocaoG') { ctx.fillStyle = 'rgba(220,240,255,0.35)'; ctx.strokeStyle = '#E8F4FF'; ctx.lineWidth = s * 0.04; ctx.beginPath(); ctx.ellipse(0, s * 0.1, s * 0.32, s * 0.36, 0, 0, TAU); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#FF3A5A'; ctx.beginPath(); ctx.ellipse(0, s * 0.16, s * 0.28, s * 0.28, 0, 0.15, Math.PI - 0.15); ctx.fill(); ctx.fillStyle = '#8A5A3A'; ctx.fillRect(-s * 0.09, -s * 0.38, s * 0.18, s * 0.14); ctx.fillStyle = 'rgba(255,255,255,0.7)'; ctx.beginPath(); ctx.ellipse(-s * 0.12, -s * 0.02, s * 0.05, s * 0.1, 0.4, 0, TAU); ctx.fill(); }
    if (tipo === 'botas') { for (const sd of [-1, 1]) { ctx.save(); ctx.translate(sd * s * 0.16, 0); ctx.fillStyle = '#5A3E2A'; ctx.strokeStyle = '#2A1A10'; ctx.lineWidth = s * 0.035; ctx.beginPath(); ctx.moveTo(-s * 0.1, -s * 0.35); ctx.lineTo(s * 0.08, -s * 0.35); ctx.lineTo(s * 0.08, s * 0.18); ctx.lineTo(s * 0.22, s * 0.25); ctx.lineTo(s * 0.22, s * 0.35); ctx.lineTo(-s * 0.12, s * 0.35); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#9FE0FF'; ctx.beginPath(); ctx.moveTo(-s * 0.12, -s * 0.1); ctx.quadraticCurveTo(-s * 0.3, -s * 0.2, -s * 0.26, -s * 0.36); ctx.quadraticCurveTo(-s * 0.18, -s * 0.2, -s * 0.1, -s * 0.2); ctx.fill(); ctx.restore(); } Valdor.brilhoRadial(ctx, 0, 0, s * 0.6, AZUL, 0.3); }
    if (tipo === 'colete') { ctx.fillStyle = '#6B4429'; ctx.strokeStyle = '#2E1C10'; ctx.lineWidth = s * 0.035; ctx.beginPath(); ctx.moveTo(-s * 0.3, -s * 0.3); ctx.lineTo(-s * 0.08, -s * 0.36); ctx.lineTo(0, -s * 0.2); ctx.lineTo(s * 0.08, -s * 0.36); ctx.lineTo(s * 0.3, -s * 0.3); ctx.lineTo(s * 0.32, s * 0.36); ctx.lineTo(-s * 0.32, s * 0.36); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#B8C0CE'; for (const sd of [-1, 1]) for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.roundRect(sd * s * 0.2 - s * 0.08, -s * 0.15 + i * s * 0.15, s * 0.16, s * 0.12, s * 0.02); ctx.fill(); ctx.stroke(); } ctx.fillStyle = '#8A6A4C'; ctx.beginPath(); ctx.ellipse(0, -s * 0.33, s * 0.34, s * 0.07, 0, 0, TAU); ctx.fill(); }
    if (tipo === 'manto') { ctx.fillStyle = '#1F2C5C'; ctx.strokeStyle = '#0C1430'; ctx.lineWidth = s * 0.035; ctx.beginPath(); ctx.moveTo(-s * 0.24, -s * 0.38); ctx.lineTo(s * 0.24, -s * 0.38); ctx.lineTo(s * 0.36, s * 0.4); ctx.lineTo(-s * 0.36, s * 0.4); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.strokeStyle = '#D9A93A'; ctx.lineWidth = s * 0.03; ctx.beginPath(); ctx.moveTo(-s * 0.06, -s * 0.36); ctx.lineTo(-s * 0.03, s * 0.38); ctx.moveTo(s * 0.06, -s * 0.36); ctx.lineTo(s * 0.03, s * 0.38); ctx.moveTo(-s * 0.34, s * 0.34); ctx.lineTo(s * 0.34, s * 0.34); ctx.stroke(); ctx.fillStyle = '#7A2638'; ctx.fillRect(-s * 0.3, s * 0.0, s * 0.6, s * 0.07); Valdor.brilhoRadial(ctx, 0, s * 0.25, s * 0.3, '127,230,255', 0.5); }
    if (tipo === 'arco') { ctx.strokeStyle = '#7A4A26'; ctx.lineWidth = s * 0.07; ctx.beginPath(); ctx.arc(-s * 0.1, 0, s * 0.42, -1.2, 1.2); ctx.stroke(); ctx.strokeStyle = '#EDE6D0'; ctx.lineWidth = s * 0.015; ctx.beginPath(); ctx.moveTo(-s * 0.1 + Math.cos(-1.2) * s * 0.42, Math.sin(-1.2) * s * 0.42); ctx.lineTo(-s * 0.1 + Math.cos(1.2) * s * 0.42, Math.sin(1.2) * s * 0.42); ctx.stroke(); }
    if (tipo === 'adagas') { for (const sd of [-1, 1]) { ctx.save(); ctx.rotate(sd * 0.5); ctx.fillStyle = '#3A2C55'; ctx.fillRect(-s * 0.04, s * 0.1, s * 0.08, s * 0.22); ctx.fillStyle = '#C8CCD8'; ctx.fillRect(-s * 0.12, s * 0.08, s * 0.24, s * 0.04); ctx.fillStyle = '#E8EEF8'; ctx.beginPath(); ctx.moveTo(-s * 0.05, s * 0.08); ctx.lineTo(0, -s * 0.42); ctx.lineTo(s * 0.05, s * 0.08); ctx.fill(); ctx.restore(); } }
    if (tipo === 'lamina') Combate.laminaRubra(ctx, 0, s * 0.42, s * 0.95, t, 0.35, { brilho: 1 });
    if (tipo === 'rede') { ctx.strokeStyle = '#DCE6F4'; ctx.lineWidth = s * 0.02; for (let i = 1; i <= 4; i++) { ctx.beginPath(); ctx.arc(0, 0, s * 0.1 * i, 0, TAU); ctx.stroke(); } for (let k = 0; k < 12; k++) { const a = (k / 12) * TAU; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(a) * s * 0.4, Math.sin(a) * s * 0.4); ctx.stroke(); ctx.fillStyle = '#5A6070'; ctx.beginPath(); ctx.arc(Math.cos(a) * s * 0.42, Math.sin(a) * s * 0.42, s * 0.03, 0, TAU); ctx.fill(); } }
    if (tipo === 'besta') { ctx.save(); ctx.rotate(-0.5); ctx.fillStyle = '#7A4A26'; ctx.fillRect(-s * 0.05, -s * 0.38, s * 0.1, s * 0.76); ctx.strokeStyle = '#D6E0EE'; ctx.lineWidth = s * 0.06; ctx.beginPath(); ctx.arc(0, s * 0.42, s * 0.42, -2.4, -0.74); ctx.stroke(); ctx.strokeStyle = '#EDE6D0'; ctx.lineWidth = s * 0.015; ctx.beginPath(); ctx.moveTo(-s * 0.31, s * 0.14); ctx.lineTo(0, s * 0.02); ctx.lineTo(s * 0.31, s * 0.14); ctx.stroke(); ctx.fillStyle = '#E8F0FF'; ctx.fillRect(-s * 0.012, -s * 0.45, s * 0.024, s * 0.5); ctx.restore(); }
    ctx.restore();
  }
  function carta3(ctx, x, y, s, item, k, t, o = {}) {
    if (k <= 0) return;
    if (item.rar !== 'lendario' && ['couro', 'pocao', 'anel', 'luvas'].includes(item.icone)) return cartaLoot(ctx, x, y, s, item, k, t, o);
    const [cor, rgb, rot] = item.rar === 'lendario' ? RARL : RAR[item.rar], w = s, h = s * 1.4;
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate(o.giro || 0);
    Valdor.brilhoRadial(ctx, 0, 0, s * (item.rar === 'lendario' ? 1.3 : 0.95), rgb, item.rar === 'lendario' ? 0.7 : 0.45);
    ctx.fillStyle = item.rar === 'lendario' ? 'rgba(40,8,12,0.82)' : 'rgba(16,20,40,0.72)'; ctx.strokeStyle = cor; ctx.lineWidth = item.rar === 'lendario' ? 8 : 5; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 26); ctx.fill(); ctx.stroke();
    const g = ctx.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); g.addColorStop(0, 'rgba(255,255,255,0.2)'); g.addColorStop(0.4, 'rgba(255,255,255,0.02)'); g.addColorStop(1, 'rgba(255,255,255,0.08)'); ctx.fillStyle = g; ctx.fill();
    ctx.save(); ctx.translate(0, -h * 0.13); iconeNovo(ctx, item.icone, s * 0.62, t); ctx.restore();
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.font = `900 ${s * 0.085}px Inter`; ctx.fillStyle = '#FFFFFF'; ctx.fillText(item.nome, 0, h * 0.2);
    ctx.font = `800 ${s * 0.07}px Inter`; ctx.fillStyle = cor; ctx.fillText(rot, 0, h * 0.28);
    ctx.fillStyle = 'rgba(0,0,0,0.5)'; ctx.beginPath(); ctx.roundRect(-w * 0.4, h * 0.33, w * 0.8, h * 0.11, h * 0.05); ctx.fill();
    ctx.font = `900 ${s * 0.1}px Inter`; ctx.fillStyle = '#9BF0A8'; ctx.fillText(item.preco, 0, h * 0.385);
    ctx.restore();
  }
  const LOOT3 = [
    { nome: 'Saco de moedas', rar: 'comum', preco: 'R$ 18,40', icone: 'moedas' },
    { nome: 'Poção grande', rar: 'comum', preco: 'R$ 4,00', icone: 'pocaoG' },
    { nome: 'Botas do vento', rar: 'raro', preco: 'R$ 35,00', icone: 'botas' },
    { nome: 'Colete do Caçador', rar: 'epico', preco: 'R$ 120,00', icone: 'colete' },
    { nome: 'Manto do Arcano', rar: 'epico', preco: 'R$ 150,00', icone: 'manto' },
  ];
  // posições da luta (Z < 17: ninguém na água)
  const PT = [0.25, 5.6], PL = [0.95, 6.9], PD = [-1.7, 4.3], LA = [-2.9, 5.6], LB = [-1.2, 6.4], LC = [-3.4, 6.4];
  const TEOV = (vida, atraso) => [vida, atraso];
  // ================= Parte 4: Cânion Vermelho =================
  window.MUNDO_3D = 'canion';
  const ARQ = { fabrica: 'criarArqueira', registroPoses: 'POSES_PADRAO' }, GIG = { fabrica: 'criarGigante', registroPoses: 'POSES_PADRAO' };
  const ASS = { fabrica: 'criarAssassina', registroPoses: 'POSES_PADRAO' }, ENC = { fabrica: 'criarEncapuzado', registroPoses: 'POSES_PADRAO' };
  const DAVIE = { fabrica: 'criarDaviEspada', registroPoses: 'DAVI_JOGO_POSES' };
  const VERDE = '120,230,120', GELO = '170,230,255', FOGO = '255,150,60';
  // câmera sempre em movimento (referências do autor): gira devagar em volta do assunto, aproxima e sobe um pouco.
  // O enquadramento escrito no plano é o do MEIO do plano; no começo e no fim a câmera está levemente girada.
  // o.mov = { orbita (rad), empurra (fração da distância), sobe (m), dist (m até o assunto) } | false
  const camDia = (api, o) => {
    window.MUNDO_3D = 'canion'; const c = { f: 1100, x: 0, y: 1.5, z: 0, cy: 900, nevoa: V().nevoa(0, true, 'canion'), ...o };
    // direção do giro fixa no plano inteiro (sorteada pela duração do plano; nunca pela posição, que muda a cada quadro)
    const h = Math.sin((api.dur || 1) * 12.9898) * 43758.5453, sem = (h - Math.floor(h)) * 2 - 1, m = o.mov === false ? null : { orbita: 0.17 * (sem > 0 ? 1 : -1), empurra: 0.08, sobe: 0.1 * (sem > 0.5 ? -1 : 1), dist: 4.2, ...(o.mov || {}) };
    if (m && api.dur) { const r = api.ease.suave(cl(api.u / api.dur)) - 0.5, D = m.dist, y0 = c.yaw || 0, px = c.x + Math.sin(y0) * D, pz = c.z + Math.cos(y0) * D, yaw = y0 + m.orbita * r, Dd = D * (1 - m.empurra * r);
      c.x = px - Math.sin(yaw) * Dd; c.z = pz - Math.cos(yaw) * Dd; c.yaw = yaw; c.y += m.sobe * r; }
    return api.camera(c);
  };
  // pose por chaves no tempo, com transição suave entre elas (antecipação → golpe → continuação, sem "pulos")
  function poseChave(r, chaves) {
    if (r <= chaves[0][0]) return chaves[0][1]; const ult = chaves[chaves.length - 1]; if (r >= ult[0]) return ult[1];
    let i = 0; while (r > chaves[i + 1][0]) i++; const [r0, A] = chaves[i], [r1, B, tipo] = chaves[i + 1], k0 = (r - r0) / (r1 - r0), c1 = 1.9, c3 = c1 + 1;
    // 'golpe': sai rápido e passa um pouco do ponto antes de assentar; 'rapido': sai rápido e freia; padrão: suave nas duas pontas
    const k = tipo === 'golpe' ? 1 + c3 * Math.pow(k0 - 1, 3) + c1 * Math.pow(k0 - 1, 2) : tipo === 'rapido' ? 1 - Math.pow(1 - k0, 3) : k0 * k0 * (3 - 2 * k0), out = {};
    for (const n of new Set([...Object.keys(A), ...Object.keys(B)])) { const a = A[n], b = B[n]; if (typeof a === 'number' || typeof b === 'number') out[n] = (typeof a === 'number' ? a : 0) + ((typeof b === 'number' ? b : 0) - (typeof a === 'number' ? a : 0)) * k; else out[n] = k < 0.5 ? (a !== undefined ? a : b) : (b !== undefined ? b : a); }
    return out;
  }
  // parada no impacto (hit-stop): o tempo congela por um instante no golpe
  const paraNoImpacto = (r, em, dura = 0.05) => (r < em ? r : r < em + dura ? em : r - dura);
  // onda no chão (anéis de luz saindo do ponto de impacto)
  const onda = (x, z, k, cor = '#FFE2B0', s = 1) => (k > 0 && k < 1 ? { tipo: 'onda', x, z, k, cor, s } : null);
  const dia = (ctx, api, cam, ents, o = {}) => noite(ctx, api, cam, ents, { dia: true, bokeh: 3, ...o });
  // ruína (masmorra de pedra, estilo da referência do autor)
  // a luta também é no cânion (pedido do autor): mesmas câmeras do cânion, luz de sol de lado nos personagens
  const camRuina = (api, o) => camDia(api, o);
  const ruina = (ctx, api, cam, ents, o = {}) => dia(ctx, api, cam, ents, o);
  const LUZ_TOCHA = { lado: 1, forca: 0.5, cor: 'rgb(255,225,180)', sombra: 0.6 };
  // barrinha de vida verde em cima da cabeça (como na referência)
  function vidaCabeca(ctx, x, y, frac, o = {}) { const w = o.w || 120, h = o.h || 14; ctx.save(); ctx.fillStyle = 'rgba(10,14,20,0.85)'; ctx.beginPath(); ctx.roundRect(x - w / 2 - 3, y - h / 2 - 3, w + 6, h + 6, 8); ctx.fill(); ctx.fillStyle = o.cor || '#4FD06A'; ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w * Math.max(0, Math.min(1, frac)), h, 6); ctx.fill(); ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.fillRect(x - w / 2 + 4, y - h / 2 + 2, w * Math.max(0, frac) - 8, 3); ctx.restore(); }
  // etiqueta verde de preço em cima da cabeça ("R$ 1.000")
  function etiqueta(ctx, x, y, txt, k = 1) { if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.font = '800 30px Inter'; const w = ctx.measureText(txt).width + 64; ctx.fillStyle = 'rgba(14,40,24,0.92)'; ctx.strokeStyle = '#4FD06A'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(-w / 2, -22, w, 44, 22); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#4FD06A'; ctx.beginPath(); ctx.arc(-w / 2 + 24, 0, 12, 0, TAU); ctx.fill(); ctx.strokeStyle = '#0E2818'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-w / 2 + 18, 0); ctx.lineTo(-w / 2 + 23, 5); ctx.lineTo(-w / 2 + 31, -5); ctx.stroke(); ctx.fillStyle = '#E8FFE8'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillText(txt, -w / 2 + 44, 1); ctx.restore(); }
  // transição de clarão: uma faixa de luz varrendo a tela (como na referência)
  function clarao(ctx, k) { if (k <= 0 || k >= 1) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); const x = -400 + k * (W + 800); ctx.globalCompositeOperation = 'screen'; for (const [w, a] of [[520, 0.35], [220, 0.7], [70, 1]]) { const g = ctx.createLinearGradient(x - w, 0, x + w, 0); g.addColorStop(0, 'rgba(200,220,255,0)'); g.addColorStop(0.5, `rgba(235,242,255,${a})`); g.addColorStop(1, 'rgba(200,220,255,0)'); ctx.fillStyle = g; ctx.fillRect(x - w, 0, w * 2, H); } ctx.restore(); }
  // Davi com a Lâmina Rubra na mão (cabo atrás dos dedos, lâmina na frente de tudo); ângulo em window.ESPADA_MAO
  window.criarDaviEspada = (o = {}, vista = 'frente') => {
    const def = window.criarDaviArcano(o, vista), mao = def.partes.find((q) => q.nome === 'mao_d'); if (!mao) return def;
    const T0 = def.alturaEmH * 0.5;
    const peca = (nome, z, so) => ({ nome, pai: 'mao_d', pivo: [0, 0.17], z, desenhar: (pc) => {
      const g = pc.ctx, m = g.getTransform(), esc = Math.hypot(m.c, m.d), e = window.ESPADA_MAO || {}, S = T0 * esc, a = e.ang || 0, dd = 0.085 * S;
      g.save(); g.setTransform(1, 0, 0, 1, m.e - dd * Math.sin(a), m.f + dd * Math.cos(a)); Combate.laminaRubra(g, 0, 0, S, e.t || 0, a, { brilho: e.brilho === undefined ? 1 : e.brilho, semAura: true, so }); g.restore();
    } });
    const zMax = Math.max(...def.partes.map((q) => q.z));
    // a mão aberta da luva vira só o punho da luva (os dedos abertos não aparecem mais por baixo do punho fechado)
    const luva = LUVA_DAVI(), ouro = Estilo.tom('ouroBordado');
    mao.desenhar = (pc) => { pc.peca(new Path2D('M -0.12 -0.04 h 0.24 v 0.2 h -0.24 Z'), luva, { sombra: 0.05 }); pc.peca(new Path2D('M -0.135 -0.07 h 0.27 v 0.1 h -0.27 Z'), ouro, { sombra: 0.05 }); };
    // mão atrás do tronco (de costas / de lado, braço do fundo): a espada também fica atrás do corpo
    const tronco = def.partes.find((q) => q.nome === 'tronco'), atras = tronco && mao.z < tronco.z, zL = atras ? mao.z + 0.002 : zMax + 1;
    const punho = { nome: 'espada_punho', pai: 'mao_d', pivo: [0, 0.17], z: atras ? mao.z + 0.003 : zMax + 2, desenhar: (pc) => {
      if (pc.modo === 'contorno') return; const g = pc.ctx, m = g.getTransform(), esc = Math.hypot(m.c, m.d), e = window.ESPADA_MAO || {}, a = e.ang || 0, S = T0 * esc, dd = 0.02 * S;
      g.save(); g.setTransform(1, 0, 0, 1, 0, 0); punhoArma(g, m.e + dd * Math.sin(a), m.f - dd * Math.cos(a), esc, a, luva, { lado: Math.sign(m.a * m.d - m.b * m.c) || 1 }); g.restore();
    } };
    def.partes.push(peca('espada_cabo', mao.z - 0.004, 'cabo'), peca('espada_lamina', zL, 'lamina'), punho);
    return def;
  };
  // cartaz de recompensa (papel velho, retrato do Davi)
  function cartaz(ctx, api, x, y, s, rot, o = {}) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
    ctx.fillStyle = 'rgba(0,0,0,0.3)'; ctx.fillRect(-195, -255, 400, 520);
    const g = ctx.createLinearGradient(0, -260, 0, 260); g.addColorStop(0, '#EAD6A8'); g.addColorStop(1, '#C9A86E'); ctx.fillStyle = g; ctx.fillRect(-200, -260, 400, 520);
    ctx.strokeStyle = '#7A5A32'; ctx.lineWidth = 6; ctx.strokeRect(-186, -246, 372, 492);
    ctx.font = '900 54px Inter'; ctx.textAlign = 'center'; ctx.fillStyle = '#7A1E16'; ctx.fillText('PROCURADO', 0, -190);
    ctx.save(); ctx.beginPath(); ctx.rect(-140, -160, 280, 270); ctx.clip(); ctx.fillStyle = '#6A4A2A'; ctx.fillRect(-140, -160, 280, 270);
    ctx.translate(0, 0); close(api, { ...(o.item || DAVIA), pose: 'parado', expressao: 'neutro' }, 0, -20, 300, {}); ctx.restore();
    ctx.strokeStyle = '#3A2414'; ctx.lineWidth = 5; ctx.strokeRect(-140, -160, 280, 270);
    ctx.font = '900 70px Inter'; ctx.fillStyle = '#2A1A0E'; ctx.fillText(o.valor || 'R$ 1.000', 0, 190);
    ctx.font = '700 26px Inter'; ctx.fillText(o.sub || 'QUEM PEGOU A LÂMINA RUBRA', 0, 232);
    ctx.restore();
  }
  // falcão (silhueta batendo asas)
  function falcao(ctx, x, y, s, t) { const a = Math.sin(t * 9) * 0.6; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = '#3A2418'; ctx.beginPath(); ctx.ellipse(0, 0, 26, 9, 0, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.moveTo(-6, 0); ctx.quadraticCurveTo(-40, -40 * a - 10, -78, -20 * a); ctx.lineTo(-10, 6); ctx.closePath(); ctx.fill(); ctx.beginPath(); ctx.moveTo(6, 0); ctx.quadraticCurveTo(40, -40 * a - 10, 78, -20 * a); ctx.lineTo(10, 6); ctx.closePath(); ctx.fill(); ctx.beginPath(); ctx.moveTo(22, -2); ctx.lineTo(36, 2); ctx.lineTo(22, 5); ctx.fill(); ctx.restore(); }
  // painel de vidro do jogo
  function painel(ctx, x, y, w, h, cor, k = 1) { ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(12,16,32,0.82)'; ctx.strokeStyle = cor; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(x, y, w, h, 28); ctx.fill(); ctx.stroke(); ctx.restore(); }
  // carta de magia (ícone desenhado + nome + custo de mana)
  function cartaMagia(ctx, x, y, s, nome, rgb, tipo, t, k = 1) {
    if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k); ctx.globalAlpha = Math.min(1, k);
    Valdor.brilhoRadial(ctx, 0, 0, 170, rgb, 0.45);
    ctx.fillStyle = 'rgba(14,18,34,0.9)'; ctx.strokeStyle = `rgb(${rgb})`; ctx.lineWidth = 6; ctx.beginPath(); ctx.roundRect(-100, -140, 200, 280, 22); ctx.fill(); ctx.stroke();
    ctx.save(); ctx.translate(0, -40);
    if (tipo === 'gelo') { for (const [dx, h, w] of [[-34, 70, 26], [0, 100, 32], [34, 64, 24]]) { const g = ctx.createLinearGradient(0, -h, 0, 30); g.addColorStop(0, '#FFFFFF'); g.addColorStop(1, '#5FC0F0'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(dx - w / 2, 30); ctx.lineTo(dx, -h + 30); ctx.lineTo(dx + w / 2, 30); ctx.closePath(); ctx.fill(); } }
    else if (tipo === 'raiz') { ctx.strokeStyle = '#6A4A2A'; ctx.lineCap = 'round'; for (const [a, l] of [[-0.6, 70], [0, 90], [0.6, 70]]) { ctx.lineWidth = 16; ctx.beginPath(); ctx.moveTo(0, 40); ctx.quadraticCurveTo(Math.sin(a) * l * 0.4 + 20 * Math.sin(t * 2 + a), 0, Math.sin(a) * l, 40 - Math.cos(a) * l); ctx.stroke(); } ctx.fillStyle = '#5ACF6A'; for (const [lx, ly] of [[-40, -20], [38, -18], [4, -48]]) { ctx.beginPath(); ctx.ellipse(lx, ly, 14, 7, 0.6, 0, TAU); ctx.fill(); } }
    else if (tipo === 'meteoro') { const g = ctx.createLinearGradient(-60, -60, 30, 30); g.addColorStop(0, 'rgba(255,220,120,0)'); g.addColorStop(1, 'rgba(255,140,40,0.9)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-70, -70); ctx.lineTo(40, 10); ctx.lineTo(10, 40); ctx.closePath(); ctx.fill(); ctx.fillStyle = '#6A3A22'; ctx.beginPath(); ctx.arc(24, 24, 30, 0, TAU); ctx.fill(); ctx.fillStyle = '#FFB040'; ctx.beginPath(); ctx.arc(30, 18, 12, 0, TAU); ctx.fill(); }
    else { ctx.strokeStyle = '#BFE6FF'; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(10, -60); ctx.lineTo(-20, 0); ctx.lineTo(14, 0); ctx.lineTo(-10, 60); ctx.stroke(); }
    ctx.restore();
    ctx.font = '900 30px Inter'; ctx.textAlign = 'center'; ctx.fillStyle = '#FFFFFF'; const pal = nome.split(' '); pal.forEach((p, i) => ctx.fillText(p, 0, 60 + i * 34 - (pal.length - 1) * 10));
    ctx.font = '800 24px Inter'; ctx.fillStyle = '#7FC8FF'; ctx.fillText('MANA 30', 0, 122);
    ctx.restore();
  }
  // selo "SAIU DO JOGO" em cima da cabeça
  function etiquetaSaiu(ctx, x, y, k) { ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.globalAlpha = Math.min(1, k * 1.5); ctx.fillStyle = 'rgba(10,30,50,0.85)'; ctx.strokeStyle = '#9FE8FF'; ctx.lineWidth = 4; ctx.beginPath(); ctx.roundRect(-150, -34, 300, 60, 16); ctx.fill(); ctx.stroke(); ctx.font = '900 34px Inter'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#DFF8FF'; ctx.fillText('SAIU DO JOGO', 0, -3); ctx.restore(); }
  // flecha 3D entre dois pontos do mundo: k = 0 (saindo) → 1 (chegou); a ponta fica no ponto B quando crava
  function flecha3d(A, B, k, o = {}) { const s = o.s || 1.4, dx = B[0] - A[0], dy = B[1] - A[1], dz = B[2] - A[2], L = Math.hypot(dx, dy, dz) || 1, recua = (0.44 * s) / L, kk = Math.min(k, 1 - (o.crava === false ? 0 : recua * 0.6));
    return { tipo: 'flecha', x: A[0] + dx * kk, y: A[1] + dy * kk, z: A[2] + dz * kk, dx, dy, dz, s, rastro: o.rastro === undefined ? (k < 1 ? 1 : 0) : o.rastro, gelo: o.gelo || 0, brilho: o.brilho || 0 }; }
  // flecha 2D detalhada (haste com veio, amarração, ponta de aço com fio, penas com nervura)
  function flecha2d(ctx, x, y, ang, len, o = {}) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); const w = Math.max(5, len * 0.045);
    if (o.rastro) { const g = ctx.createLinearGradient(-len * 3, 0, -len * 0.4, 0); g.addColorStop(0, 'rgba(190,255,210,0)'); g.addColorStop(1, `rgba(220,255,230,${0.7 * o.rastro})`); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-len * 3, 0); ctx.lineTo(-len * 0.4, -w * 1.4); ctx.lineTo(-len * 0.4, w * 1.4); ctx.closePath(); ctx.fill(); }
    const gh = ctx.createLinearGradient(0, -w / 2, 0, w / 2); gh.addColorStop(0, '#D9A66A'); gh.addColorStop(0.5, '#A8743F'); gh.addColorStop(1, '#6A4626'); ctx.fillStyle = gh; ctx.fillRect(-len, -w / 2, len, w);
    ctx.fillStyle = '#3A2414'; ctx.fillRect(-w * 2.2, -w * 0.65, w * 1.6, w * 1.3); ctx.fillRect(-len - w * 0.6, -w * 0.6, w * 0.9, w * 1.2);
    const gp = ctx.createLinearGradient(0, -w * 2, 0, w * 2); gp.addColorStop(0, '#F4F8FC'); gp.addColorStop(0.5, '#B8C4D2'); gp.addColorStop(1, '#6E7C8C'); ctx.fillStyle = gp; ctx.beginPath(); ctx.moveTo(-w * 0.6, -w * 1.7); ctx.lineTo(w * 3.6, 0); ctx.lineTo(-w * 0.6, w * 1.7); ctx.lineTo(0, 0); ctx.closePath(); ctx.fill(); ctx.strokeStyle = 'rgba(255,255,255,0.9)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(-w * 0.4, -w * 1.4); ctx.lineTo(w * 3.4, 0); ctx.stroke();
    for (const sd of [-1, 1]) { ctx.fillStyle = sd < 0 ? '#4FD27A' : '#2E9A52'; ctx.beginPath(); ctx.moveTo(-len + w * 0.6, 0); ctx.quadraticCurveTo(-len + w * 2, sd * w * 3.2, -len + w * 7, sd * w * 2.6); ctx.lineTo(-len + w * 8.2, sd * w * 0.5); ctx.closePath(); ctx.fill(); ctx.strokeStyle = 'rgba(20,60,30,0.5)'; ctx.lineWidth = 1; for (let i = 1; i < 5; i++) { ctx.beginPath(); ctx.moveTo(-len + w * (1 + i * 1.5), sd * w * 0.4); ctx.lineTo(-len + w * (0.4 + i * 1.5), sd * w * 2.4); ctx.stroke(); } }
    ctx.restore();
  }
  // muralha de gelo em perspectiva (blocos pontudos subindo do chão), rachaduras e lascas
  function muralhaGelo(ctx, cam, X, Z, larg, k, t, rach = 0) {
    if (k <= 0) return; const n = 9;
    ctx.save();
    for (let i = 0; i < n; i++) {
      const s = i / (n - 1) - 0.5, x = X + s * larg, h = (1.4 + 0.6 * rnd(i * 3.1)) * Math.min(1, k * 1.6 - i * 0.04), w = 0.32 + 0.12 * rnd(i);
      if (h <= 0) continue;
      const a = cam.p(x - w, 0, Z + rnd(i * 7) * 0.2), b = cam.p(x + w, 0, Z + rnd(i * 7) * 0.2), c = cam.p(x + (rnd(i * 5) - 0.5) * 0.2, h, Z);
      const g = ctx.createLinearGradient(c.x, c.y, a.x, a.y); g.addColorStop(0, 'rgba(240,252,255,0.95)'); g.addColorStop(0.5, 'rgba(150,215,245,0.85)'); g.addColorStop(1, 'rgba(70,150,210,0.8)');
      ctx.fillStyle = g; ctx.strokeStyle = 'rgba(255,255,255,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(c.x, c.y); ctx.lineTo(b.x, b.y); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.strokeStyle = 'rgba(255,255,255,0.6)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo((a.x + c.x) / 2, (a.y + c.y) / 2); ctx.lineTo((b.x + c.x) / 2 + 10, (b.y + c.y) / 2 + 30); ctx.stroke();
      if (rach > 0 && rnd(i * 11) < rach) { ctx.strokeStyle = 'rgba(30,60,90,0.8)'; ctx.lineWidth = 3; const mx = (a.x + b.x + c.x) / 3, my = (a.y + b.y + c.y) / 3; ctx.beginPath(); ctx.moveTo(mx, my); for (let j = 0; j < 4; j++) ctx.lineTo(mx + (rnd(i + j) - 0.5) * 80, my + (rnd(i * 2 + j) - 0.5) * 120); ctx.stroke(); }
    }
    // geada no chão
    const q = cam.p(X, 0, Z); ctx.globalAlpha = 0.5 * Math.min(1, k); ctx.fillStyle = 'rgba(230,248,255,0.8)'; ctx.beginPath(); ctx.ellipse(q.x, q.y, larg * q.s * 0.7, larg * q.s * 0.12, 0, 0, TAU); ctx.fill();
    ctx.restore();
  }
  // raízes rasgando o chão e enrolando o alvo (screen-space a partir dos pés)
  function raizes(ctx, cam, X, Z, alt, k, t) {
    if (k <= 0) return; const q = cam.p(X, 0, Z), hp = alt * q.s;
    ctx.save(); ctx.lineCap = 'round';
    for (let i = 0; i < 7; i++) {
      const lado = i % 2 ? 1 : -1, x0 = q.x + lado * (0.3 + rnd(i) * 0.6) * hp * 0.5, alto = (0.25 + rnd(i * 3) * 0.55) * hp * Math.min(1, k * 1.3);
      const g = ctx.createLinearGradient(x0, q.y, x0, q.y - alto); g.addColorStop(0, '#3A2414'); g.addColorStop(1, '#8A6A3A');
      ctx.strokeStyle = g; ctx.lineWidth = (0.05 + rnd(i * 5) * 0.03) * hp;
      ctx.beginPath(); ctx.moveTo(x0, q.y); ctx.bezierCurveTo(x0 + lado * 0.3 * hp, q.y - alto * 0.4, q.x - lado * 0.35 * hp + Math.sin(t * 3 + i) * 6, q.y - alto * 0.7, q.x + lado * 0.05 * hp, q.y - alto); ctx.stroke();
      ctx.fillStyle = '#5ACF6A'; ctx.beginPath(); ctx.ellipse(q.x + lado * 0.05 * hp, q.y - alto, 0.05 * hp, 0.022 * hp, lado, 0, TAU); ctx.fill();
    }
    ctx.fillStyle = 'rgba(70,40,20,0.6)'; ctx.beginPath(); ctx.ellipse(q.x, q.y, 0.7 * hp, 0.08 * hp, 0, 0, TAU); ctx.fill();
    ctx.restore();
  }
  // raízes enroladas no corpo: cada raiz sobe do chão e dá voltas em volta das pernas, do tronco e dos braços
  function raizesNoCorpo(ctx, rig, k, t) {
    if (!rig || !rig.pontoMundo || k <= 0) return;
    const e = rig.escalaPx, partes = [['canela_d', 0, 1, 0], ['coxa_d', 0, 1, 0.12], ['canela_e', 0, 1, 0.05], ['coxa_e', 0, 1, 0.17], ['tronco', -0.05, -1.1, 0.3], ['antebraco_d', 0, 0.9, 0.45], ['antebraco_e', 0, 0.9, 0.5]];
    ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    partes.forEach(([nome, y0, y1, atraso], j) => {
      const kk = Math.max(0, Math.min(1, (k - atraso) / 0.45)); if (kk <= 0) return;
      const n = 22, larg = (nome === 'tronco' ? 0.3 : 0.12) * e, voltas = nome === 'tronco' ? 2.2 : 2.8, pts = [];
      for (let i = 0; i <= n * kk; i++) { const f = i / n, y = y0 + (y1 - y0) * f, a = rig.pontoMundo(nome, [0, y]), b = rig.pontoMundo(nome, [0.1, y]), nx = b.x - a.x, ny = b.y - a.y, nl = Math.hypot(nx, ny) || 1, ang = f * voltas * Math.PI * 2 + j; pts.push([a.x + (nx / nl) * Math.sin(ang) * larg, a.y + (ny / nl) * Math.sin(ang) * larg, Math.cos(ang)]); }
      // parte de trás da volta (mais escura e fina) e parte da frente (grossa, com brilho)
      for (const frente of [false, true]) for (let i = 1; i < pts.length; i++) {
        const [x0, y0p, z0] = pts[i - 1], [x1, y1p, z1] = pts[i]; if ((z0 + z1 > 0) !== frente) continue;
        ctx.strokeStyle = frente ? '#5A3A1E' : '#2E1C10'; ctx.lineWidth = (frente ? 0.075 : 0.05) * e; ctx.beginPath(); ctx.moveTo(x0, y0p); ctx.lineTo(x1, y1p); ctx.stroke();
        if (frente) { ctx.strokeStyle = 'rgba(190,140,80,0.6)'; ctx.lineWidth = 0.018 * e; ctx.beginPath(); ctx.moveTo(x0, y0p - 0.02 * e); ctx.lineTo(x1, y1p - 0.02 * e); ctx.stroke(); }
      }
      // folhas brotando nas raízes
      for (let i = 3; i < pts.length; i += 6) if (pts[i][2] > 0) { ctx.fillStyle = '#5ACF6A'; ctx.beginPath(); ctx.ellipse(pts[i][0] + 0.04 * e, pts[i][1], 0.05 * e, 0.022 * e, 0.6 + j, 0, TAU); ctx.fill(); ctx.strokeStyle = '#2E7A3A'; ctx.lineWidth = 0.006 * e; ctx.stroke(); }
    });
    // raízes grossas saindo do chão em volta dos pés
    const pe = rig.pontoMundo('pe_d', [0, 0.05]), pe2 = rig.pontoMundo('pe_e', [0, 0.05]), cx = (pe.x + pe2.x) / 2, cy = Math.max(pe.y, pe2.y);
    for (let i = 0; i < 6; i++) { const lado = i % 2 ? 1 : -1, x0 = cx + lado * (0.25 + 0.12 * i) * e * Math.min(1, k * 2); ctx.strokeStyle = '#4A2E18'; ctx.lineWidth = 0.09 * e * (1 - i * 0.1); ctx.beginPath(); ctx.moveTo(x0, cy + 0.02 * e); ctx.quadraticCurveTo((x0 + cx) / 2, cy - 0.18 * e * Math.min(1, k * 2), cx + lado * 0.08 * e, cy - 0.05 * e); ctx.stroke(); }
    ctx.restore();
  }
  // meteoro (rocha em chamas com rastro)
  function meteoro(ctx, x, y, s, t) {
    ctx.save(); ctx.globalCompositeOperation = 'screen';
    for (let i = 0; i < 12; i++) { const f = i / 12, g = ctx.createRadialGradient(x - f * s * 3.2, y - f * s * 4.2, 0, x - f * s * 3.2, y - f * s * 4.2, s * (1.1 - f * 0.6)); g.addColorStop(0, `rgba(255,${200 - f * 100},80,${0.5 * (1 - f)})`); g.addColorStop(1, 'rgba(255,90,30,0)'); ctx.fillStyle = g; ctx.fillRect(x - f * s * 3.2 - s, y - f * s * 4.2 - s, s * 2, s * 2); }
    ctx.restore(); ctx.save(); Valdor.brilhoRadial(ctx, x, y, s * 2.4, FOGO, 0.7);
    ctx.fillStyle = '#4A2A1A'; ctx.beginPath(); for (let i = 0; i < 10; i++) { const a = (i / 10) * TAU, r = s * (0.55 + 0.12 * rnd(i)); ctx.lineTo(x + Math.cos(a) * r, y + Math.sin(a) * r); } ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#FF9A30'; ctx.beginPath(); ctx.arc(x + s * 0.15, y + s * 0.15, s * 0.3, 0, TAU); ctx.fill(); ctx.fillStyle = '#FFE08A'; ctx.beginPath(); ctx.arc(x + s * 0.22, y + s * 0.22, s * 0.14, 0, TAU); ctx.fill();
    ctx.restore();
  }
  // explosão de fogo (bola + onda + brasas)
  function explosao(ctx, x, y, s, k, t) {
    if (k <= 0 || k > 1.4) return; const v = 1 - Math.min(1, k / 1.4);
    ctx.save(); ctx.globalCompositeOperation = 'screen';
    for (const [r, c, a] of [[1.3, '255,240,180', 0.9], [1.0, '255,170,60', 0.85], [0.7, '255,90,30', 0.7]]) { const g = ctx.createRadialGradient(x, y, 0, x, y, s * r * (0.5 + k)); g.addColorStop(0, `rgba(${c},${a * v})`); g.addColorStop(1, `rgba(${c},0)`); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, s * r * (0.5 + k), 0, TAU); ctx.fill(); }
    ctx.restore(); Noite.fumaca(ctx, x, y + s * 0.3, s * 1.1, Math.min(0.95, k * 0.7), { seed: 9, cor: '90,70,60', sobe: 1.2, largura: 1.6, n: 20 }); brasas(ctx, x, y, s * 2.4, t, v, 7);
  }
  // pegadas aparecendo na poeira
  function pegadas(ctx, cam, pts, k) { ctx.save(); pts.forEach(([X, Z], i) => { const a = Math.min(1, k * pts.length - i); if (a <= 0) return; const q = cam.p(X, 0.01, Z); ctx.fillStyle = `rgba(90,40,20,${0.55 * a})`; ctx.beginPath(); ctx.ellipse(q.x, q.y, 0.09 * q.s, 0.03 * q.s, 0, 0, TAU); ctx.fill(); Noite.fumaca(ctx, q.x, q.y, 0.15 * q.s, Math.min(0.9, (k * pts.length - i) * 0.4), { seed: i, cor: '220,170,120', sobe: 0.3, n: 6 }); }); ctx.restore(); }
  // relógio da recompensa
  function relogio(ctx, x, y, txt, k = 1, tam = 64) { ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(40,6,10,0.85)'; ctx.strokeStyle = '#FF5A4A'; ctx.lineWidth = 4; ctx.beginPath(); ctx.roundRect(x - tam * 3.1, y - tam * 0.85, tam * 6.2, tam * 1.5, 18); ctx.fill(); ctx.stroke(); ctx.font = `900 ${tam}px Inter`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#FFD0C8'; ctx.fillText('⏱ ' + txt, x, y); ctx.restore(); }
  const D0 = [-0.55, 5.2], T0P = [0.6, 5.5];
  // conversa andando: câmera de costas na frente deles, fechada em quem fala (boca mexendo com a voz)
  function papo(ctx, u, d, api, quem, eD, eT, o = {}) {
    const anda = o.para ? Math.max(0, 0.4 - u * 0.5) : 1, z = 0.4 + u * 0.75 * anda, dav = quem === 'davi';
    const cam = camDia(api, { x: dav ? 0.32 : -0.38, y: 1.6, z: z + 1.75, cy: 740, f: 1450, yaw: Math.PI });
    dia(ctx, api, cam, [
      { f: () => api.personagem3d(cam, { ...DAVIA, pose: 'parado', expressao: eD, voz: 'davi' }, 0.45, z, 1.76, o.para ? { rumo: Math.PI - 0.5 } : { caminharFrontal: api.t * 1.25, rumo: Math.PI }) },
      { f: () => api.personagem3d(cam, { ...TEOG, pose: 'parado', expressao: eT, voz: 'teo' }, -0.5, z + 0.1, 1.8, { caminharFrontal: api.t * 1.25 + 0.5, rumo: Math.PI }) },
    ], { forca: 0.3, bokeh: 6 });
  }
  const borda = (z, lado) => V().canParede(z, lado, V().CAN_ALT);

  // ================= Parte 5: o Cânion Vermelho de noite =================
  // câmera de noite: a mesma do cânion, com a névoa azul da noite
  const camCan = (api, o) => camDia(api, { nevoa: V().nevoa(1, false, 'canion'), ...o });
  const CAC = (v, arma) => ({ fabrica: 'criarCacadorNoite', opcoes: { variante: v, ...(arma !== undefined ? { arma } : {}) }, registroPoses: 'POSES_PADRAO' });
  const LIDER5 = { fabrica: 'criarLadrao', opcoes: { lider: true, estilo: 'D' }, registroPoses: 'LADRAO_POSES' };
  const POSE_TOCHA = { braco_d: 10, antebraco_d: -12, braco_e: -38, antebraco_e: -115, mao_e: 10, coxa_d: 4, coxa_e: -4, tronco: 2 };
  function fundoFicha(ctx, titulo, sub) {
    const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#1A1838'); g.addColorStop(0.6, '#2A1E3E'); g.addColorStop(1, '#3A2230'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    for (let i = 0; i < 90; i++) { const x = (i * 397) % W, y = (i * 211) % 700; ctx.fillStyle = `rgba(220,230,255,${0.2 + (i % 5) * 0.1})`; ctx.fillRect(x, y, 2, 2); }
    ctx.save(); ctx.font = '900 64px Inter'; ctx.fillStyle = '#FFFFFF'; ctx.textAlign = 'center'; ctx.fillText(titulo, W / 2, 120); ctx.font = '700 32px Inter'; ctx.fillStyle = '#BFC8E8'; sub.split('\\n').forEach((l, i) => ctx.fillText(l, W / 2, 178 + i * 40)); ctx.restore();
  }
  function rotuloFicha(ctx, x, y, nome, extra) { ctx.save(); ctx.textAlign = 'center'; ctx.font = '800 32px Inter'; ctx.fillStyle = '#FFE6A0'; ctx.fillText(nome, x, y); if (extra) { ctx.font = '600 25px Inter'; ctx.fillStyle = '#C8D0E8'; extra.split('\n').forEach((l, i) => ctx.fillText(l, x, y + 36 + i * 30)); } ctx.restore(); }
  function sombraPe(ctx, x, y, w) { ctx.save(); ctx.fillStyle = 'rgba(0,0,0,0.35)'; ctx.beginPath(); ctx.ellipse(x, y, w, w * 0.18, 0, 0, TAU); ctx.fill(); ctx.restore(); }
  // ---------- transformação do Téo no cânion ----------
  const FERA5 = (e, semArma) => ({ fabrica: 'criarTeoFera', opcoes: { estagio: e, roupa: 'B', semArma }, registroPoses: 'TEO_FERA_POSES' });
  const PD5 = [-0.55, 3.0], PT5 = [0.55, 3.3];                     // Davi e Téo lado a lado
  const LUA5 = { ...LUZ_LUA, forca: 0.8 };
  const nt = (ctx, api, cam, ents, o = {}) => noite(ctx, api, cam, ents, { noite: 1, forca: 0.3, ...o });
  // olhos acesos do Téo na tela (a partir do rig)
  const olhosTeo = (ctx, rig, r, k, t, vista = 'frente') => { if (!rig || !rig.pontoMundo || k <= 0) return; const xs = vista === 'tq' ? [0.12, 0.38] : [-0.19, 0.19]; Noite.olhos(ctx, xs.map((x) => { const p = rig.pontoMundo('cabeca', [x, -0.37]); return [p.x, p.y]; }), r, k, t); };
  // placa em cima da cabeça trocando (TÉO · NV 12 → FERA · NV ???)
  function placaNivel(ctx, x, y, txt, cor, k = 1) { if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.font = '800 34px Inter'; const w = ctx.measureText(txt).width + 48; ctx.fillStyle = 'rgba(12,12,20,0.88)'; ctx.strokeStyle = cor; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(-w / 2, -26, w, 52, 14); ctx.fill(); ctx.stroke(); ctx.fillStyle = cor; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(txt, 0, 2); ctx.restore(); }
  // pedrinhas despencando das paredes (o uivo faz o cânion tremer)
  function pedrinhas(ctx, api, k, seed = 3) { if (k <= 0) return; ctx.save(); for (let i = 0; i < 26; i++) { const lado = i % 2 ? 1 : -1, f = ((api.t * (0.5 + (i % 5) * 0.12) + i * 0.137 + seed) % 1), x = W / 2 + lado * (300 + ((i * 97) % 220)), y = -40 + f * 1300, r = 4 + (i % 4) * 3; ctx.fillStyle = `rgba(60,34,40,${0.85 * k})`; ctx.beginPath(); ctx.arc(x + Math.sin(f * 6 + i) * 12, y, r, 0, TAU); ctx.fill(); } ctx.restore(); }
  // capa verde rasgada caindo (2D, em tela)
  function capaCaindo(ctx, x, y, s, k) { if (k <= 0 || k >= 1) return; ctx.save(); ctx.translate(x - 0.3 * s * k, y + 0.9 * s * k * k); ctx.rotate(-0.9 * k); ctx.globalAlpha = 1 - Math.max(0, k - 0.75) * 4; ctx.fillStyle = '#2E5A34'; ctx.strokeStyle = '#1A2A1C'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-0.3 * s, 0); ctx.lineTo(0.28 * s, 0.05 * s); ctx.lineTo(0.36 * s, 0.6 * s); ctx.lineTo(0.18 * s, 0.52 * s); ctx.lineTo(0.08 * s, 0.7 * s); ctx.lineTo(-0.1 * s, 0.55 * s); ctx.lineTo(-0.34 * s, 0.66 * s); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore(); }

  // passo pesado da fera vista de frente (um passo de cada vez): k = número do passo (alterna a perna), p = 0..1 dentro do passo
  //   0–0,2 joga o peso para a perna de apoio · 0,15–0,7 levanta e traz a outra perna (joelho dobra, corpo sobe)
  //   0,7 pisa: o corpo afunda, a cabeça dá um tranco, o braço do outro lado balança · 0,7–1 assenta com um repique
  //   p = null → parada entre passos: respira pesado (ombros sobem e descem), cabeça baixa, garras abertas
  function passoFera(k, p, t) {
    // vista de frente: tronco/cabeça/quadril giram NO PLANO DA TELA (inclinam para o lado), então ficam quase retos
    const G = window.TEO_LOBISOMEM_POSES.garras.angulos, o = { ...G, tronco: 0, cabeca: 0 };
    const sm = (a, b, x) => { const q = cl((x - a) / (b - a)); return q * q * (3 - 2 * q); };
    if (p === null) {
      const r = Math.sin(t * 3.2), r2 = Math.sin(t * 3.2 + 0.9);
      Object.assign(o, { tronco: 0.8 * r, cabeca: -1 * r2, braco_d: G.braco_d + 3 * r, braco_e: G.braco_e - 3 * r, antebraco_d: G.antebraco_d - 4 * r2, antebraco_e: G.antebraco_e + 4 * r2, _desloca: [0, 0.02 * r] });
      return o;
    }
    const perna = k % 2 ? 'e' : 'd', s = perna === 'd' ? 1 : -1, apoio = -s;           // _d fica à esquerda da tela (vista de frente)
    const peso = sm(0, 0.2, p) * (1 - sm(0.72, 1, p));                                    // peso na perna de apoio
    const sobe = Math.sin(Math.PI * cl((p - 0.15) / 0.55));                               // perna no ar
    const pisa = p > 0.7 ? Math.exp(-(p - 0.7) * 9) * Math.sin(Math.min(1, (p - 0.7) / 0.08) * Math.PI / 2) : 0; // tranco da pisada
    const rep = p > 0.78 ? -0.35 * Math.sin((p - 0.78) / 0.22 * Math.PI) : 0;            // repique ao assentar
    o['coxa_' + perna] = (G['coxa_' + perna] || 0) + s * 3 * sobe;
    o['canela_' + perna] = (G['canela_' + perna] || 0) + s * 10 * sobe;
    o['pe_' + perna] = (G['pe_' + perna] || 0) - s * 6 * sobe;
    o['_dy_coxa_' + perna] = -0.34 * sobe;
    const outra = perna === 'd' ? 'e' : 'd';
    o['coxa_' + outra] = (G['coxa_' + outra] || 0) - s * 4 * peso; o['canela_' + outra] = (G['canela_' + outra] || 0) - s * 8 * peso;
    // braço do lado oposto à perna vai à frente (abre), o do mesmo lado recolhe; garras balançando com o tranco
    o['braco_' + outra] = (G['braco_' + outra] || 0) - s * (10 * sobe + 8 * pisa); o['antebraco_' + outra] = (G['antebraco_' + outra] || 0) - s * 14 * sobe;
    o['braco_' + perna] = (G['braco_' + perna] || 0) + s * 6 * sobe; o['mao_' + perna] = (G['mao_' + perna] || 0) + s * 10 * pisa;
    o.quadril = 2 * apoio * peso; o.tronco = 2 * apoio * peso; o.cabeca = -1.5 * apoio * peso;
    o['braco_' + outra] -= s * 8 * sobe; o['braco_' + perna] += s * 10 * sobe;
    o._desloca = [0.03 * apoio * peso, -0.05 * sobe + 0.08 * pisa + 0.03 * rep];
    // o tranco da pisada vai para o tronco e os joelhos (o corpo afunda sem tirar os pés do chão)
    o['canela_' + outra] += -s * 10 * pisa; o['coxa_' + outra] += -s * 3 * pisa;
    return o;
  }
  // ---------- visão do Davi (câmera nos olhos dele) ----------
  // passos: [[segundo em que começa, índice do passo]] · cada passo anda 0,8 m em 0,55 s; entre eles a fera para e rosna
  function povFera(ctx, u, d, api, o) {
    const X = PD5[0] + 0.12, Z0 = PD5[1] + o.z0, DUR = 0.85;
    let anda = o.passos.length ? o.passos[0][1] : 0, passo = null, pisada = -9;
    const sm = (a, b, x) => { const q = cl((x - a) / (b - a)); return q * q * (3 - 2 * q); };
    for (const [t0, k] of o.passos) { const p = cl((u - t0) / DUR); if (u >= t0) { anda = k + sm(0.18, 0.74, p); if (p < 1) passo = [k, p]; pisada = t0 + 0.72 * DUR; } }
    const base = o.passos.length ? o.passos[0][1] : 0, FZ = Z0 - 0.5 * (anda - base) - (o.perto || 0) * 0.5;
    const imp = Math.max(0, 1 - (u - pisada) / 0.4) * (u >= pisada ? 1 : 0);
    const cam = camCan(api, { x: PD5[0] + Math.sin(api.t * 1.7) * 0.012, y: 1.62 + Math.sin(api.t * 2.3) * 0.01 - 0.03 * imp, z: PD5[1] - 0.15 * (o.perto || 0), cy: 1200 - 100 * (o.perto || 0), f: 2000 - 250 * (o.perto || 0), yaw: 0.02 + Math.sin(api.t * 1.1) * 0.006, mov: false });
    nt(ctx, api, cam, [{ f: () => api.personagem3d(cam, { ...LOBO, pose: (() => { const ps = passoFera(passo ? passo[0] : 0, passo ? passo[1] : null, api.t); if (o.perto) { ps._desloca = [(ps._desloca || [0, 0])[0], (ps._desloca || [0, 0])[1] + 0.12 * o.perto]; } return ps; })(), expressao: passo ? 'raiva' : 'rugido' }, X, FZ, 2.55, { y: -0.12, parado: true, olhaPara: [PD5[0], PD5[1] - 3], luz: LUA5 }) }], {
      forca: 0, bokeh: 3, fx: { borrao: [Math.sin(api.t * 40) * 6 * imp, Math.cos(api.t * 37) * 6 * imp] },
      fim: () => {
        // chão some no escuro embaixo do quadro (as pernas ficam fora de vista)
        { const gb = ctx.createLinearGradient(0, H * 0.72, 0, H); gb.addColorStop(0, 'rgba(6,4,14,0)'); gb.addColorStop(1, 'rgba(6,4,14,0.85)'); ctx.fillStyle = gb; ctx.fillRect(0, H * 0.72, W, H * 0.28); }
        maoPOV(ctx, o.maoK || 0, api.t);
        // bordas escuras de quem está olhando (visão de primeira pessoa) e o coração batendo
        const bat = 0.5 + 0.5 * Math.pow(Math.max(0, Math.sin(api.t * 7.5)), 8), v = ctx.createRadialGradient(W / 2, H * 0.48, H * 0.26, W / 2, H * 0.5, H * 0.75);
        v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(4,2,10,${0.55 + 0.12 * bat})`); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
      },
    });
  }
  // a mão do Davi entrando no quadro por baixo, aberta (manga azul com punho dourado e a luva com a pedra azul)
  function maoPOV(ctx, k, t) {
    if (k <= 0) return; const e = 1 - Math.pow(1 - k, 3), x = 700 + 40 * (1 - e), y = H + 260 - 720 * e, bal = Math.sin(t * 2) * 6;
    ctx.save(); ctx.translate(x, y + bal); ctx.rotate(-0.12);
    const g = ctx.createLinearGradient(-120, 0, 120, 0); g.addColorStop(0, '#1E2C6A'); g.addColorStop(0.5, '#3448A8'); g.addColorStop(1, '#1A2660');
    ctx.fillStyle = g; ctx.strokeStyle = '#0C1230'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(-130, 700); ctx.lineTo(-105, 120); ctx.lineTo(105, 120); ctx.lineTo(140, 700); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#D9B44A'; ctx.beginPath(); ctx.roundRect(-112, 96, 224, 46, 14); ctx.fill(); ctx.stroke();
    const luva = '#22306E', luz = '#3E56B8';
    ctx.fillStyle = luva; ctx.beginPath(); ctx.roundRect(-95, -60, 190, 170, 50); ctx.fill(); ctx.stroke();
    for (const [dx, h, a] of [[-66, 150, -0.12], [-22, 175, -0.03], [22, 170, 0.04], [64, 140, 0.13]]) { ctx.save(); ctx.translate(dx, -40); ctx.rotate(a); ctx.beginPath(); ctx.roundRect(-20, -h, 40, h + 20, 20); ctx.fill(); ctx.stroke(); ctx.fillStyle = luz; ctx.fillRect(-8, -h + 22, 8, h - 50); ctx.fillStyle = luva; ctx.restore(); }
    ctx.save(); ctx.translate(-92, 30); ctx.rotate(-0.85); ctx.beginPath(); ctx.roundRect(-22, -120, 44, 135, 22); ctx.fill(); ctx.stroke(); ctx.restore();
    const gl = ctx.createRadialGradient(0, 30, 0, 0, 30, 70); gl.addColorStop(0, 'rgba(140,210,255,0.9)'); gl.addColorStop(1, 'rgba(80,160,255,0)'); ctx.fillStyle = gl; ctx.beginPath(); ctx.arc(0, 30, 70, 0, TAU); ctx.fill();
    ctx.fillStyle = '#BFE8FF'; ctx.beginPath(); ctx.moveTo(0, 6); ctx.lineTo(16, 30); ctx.lineTo(0, 54); ctx.lineTo(-16, 30); ctx.closePath(); ctx.fill();
    ctx.restore();
  }

  // ---------- rede de prata (caçador → fera) ----------
  const PC5 = [2.3, 9.2], PF5 = [0.7, 4.4];                       // caçador da rede e a fera
  const POSE_GIRA = (t) => ({ braco_d: 150 + 12 * Math.sin(t * 10), antebraco_d: -25 + 15 * Math.sin(t * 10 + 1), braco_e: -38, antebraco_e: -115, mao_e: 10, coxa_d: 8, canela_d: -6, coxa_e: -8, canela_e: 6 });
  const POSE_JOGA = (k) => poseChave(k, [[0, POSE_GIRA(0)], [0.35, { braco_d: 165, antebraco_d: -40, braco_e: -38, antebraco_e: -115, tronco: -6, coxa_d: 10, coxa_e: -10 }], [0.6, { braco_d: 40, antebraco_d: 10, braco_e: -38, antebraco_e: -115, tronco: 10, coxa_d: 14, canela_d: -10, coxa_e: -12, canela_e: 8 }, 'golpe']]);
  // trajeto da rede: arco da mão do caçador até a fera
  const caminhoRede = (k, de, ate, sobe = 1.0) => { const x = de[0] + (ate[0] - de[0]) * k, z = de[2] + (ate[2] - de[2]) * k, y = de[1] + (ate[1] - de[1]) * k + sobe * 4 * k * (1 - k); return [x, y, z]; };
  // ---------- HUD do Davi na luta: vida + MANA (pedido do autor: a mana desce a cada magia) ----------
  // mana: 0..1 agora; antes: valor antes da última magia (o pedaço gasto some devagar, em azul claro)
  // HUD do Davi (pedido do autor): a MANA só aparece quando ele usa magia; a VIDA só quando ele leva dano.
  // o = { aMana: 0..1 (aparece), custo, kCusto, aVida: 0..1, vida, vidaAntes }
  const aparece = (r, a, b) => cl((r - a) / 0.08) * (1 - cl((r - (b - 0.08)) / 0.08));
  function hudDavi(ctx, api, vida, mana, antes, o = {}) {
    const aV = o.aVida || 0, aM = o.aMana || 0;
    if (aV > 0) Combate.hud(ctx, 40, 150, 'DAVI', 14, vida, o.vidaAntes === undefined ? vida : o.vidaAntes, { max: 220, w: 300, corRetrato: '#2F4FA8', t: api.t, alfa: aV });
    if (aM <= 0) return;
    const y0 = aV > 0 ? 280 : 150, x = 170, w = 300, h = 26, y = y0 + 52;
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = aM; ctx.translate(-30 * (1 - aM), 0);
    ctx.fillStyle = 'rgba(12,16,34,0.8)'; ctx.beginPath(); ctx.roundRect(40, y0, 470, 100, 24); ctx.fill(); ctx.strokeStyle = 'rgba(120,190,255,0.6)'; ctx.lineWidth = 3; ctx.stroke();
    ctx.fillStyle = '#2F4FA8'; ctx.beginPath(); ctx.arc(100, y0 + 50, 36, 0, TAU); ctx.fill(); ctx.strokeStyle = '#8AD8FF'; ctx.lineWidth = 3; ctx.stroke();
    ctx.fillStyle = '#BFE8FF'; ctx.beginPath(); ctx.moveTo(100, y0 + 28); ctx.lineTo(114, y0 + 50); ctx.lineTo(100, y0 + 72); ctx.lineTo(86, y0 + 50); ctx.closePath(); ctx.fill();
    ctx.font = '800 28px Inter'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#FFFFFF'; ctx.fillText('DAVI', x, y0 + 26); ctx.fillStyle = '#8AD8FF'; ctx.fillText('MANA', x + 82, y0 + 26);
    ctx.fillStyle = 'rgba(0,0,0,0.6)'; ctx.beginPath(); ctx.roundRect(x, y, w, h, h / 2); ctx.fill();
    if (antes !== undefined && antes > mana) { ctx.fillStyle = 'rgba(210,245,255,0.9)'; ctx.beginPath(); ctx.roundRect(x, y, w * cl(antes), h, h / 2); ctx.fill(); }
    const g = ctx.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#8AD8FF'); g.addColorStop(1, '#2A6FE0'); ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(x, y, Math.max(h * 0.5, w * cl(mana)), h, h / 2); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.fillRect(x + 6, y + 4, Math.max(0, w * cl(mana) - 12), 5);
    ctx.font = '800 20px Inter'; ctx.fillStyle = '#FFFFFF'; ctx.textAlign = 'center'; ctx.fillText(`${Math.round(mana * 100)}/100`, x + w / 2, y + h / 2 + 1);
    if (o.custo && o.kCusto > 0 && o.kCusto < 1) { ctx.globalAlpha = aM * Math.sin(Math.PI * o.kCusto); ctx.font = '900 38px Inter'; ctx.fillStyle = '#8AD8FF'; ctx.strokeStyle = '#0C1430'; ctx.lineWidth = 6; const tx = x + w * cl(mana) + 40, ty = y - 30 - 40 * o.kCusto; ctx.strokeText('-' + o.custo, tx, ty); ctx.fillText('-' + o.custo, tx, ty); }
    ctx.restore();
  }
  // mana ao longo da luta (100 → gelo 75 → relâmpago 65 → raízes 35 → meteoro 5)
  const MANA = { inicio: 1, gelo: 0.75, raio: 0.65, raizes: 0.35, meteoro: 0.05 };
  const gasta = (de, para, k) => de + (para - de) * cl(k);
  // ---------- cartaz de recompensa do Téo num visor ----------
  function cartazTeo(ctx, api, x, y, s, k) {
    if (k <= 0) return; zoomEm(ctx, x, y, k * s, () => {
      ctx.save(); ctx.fillStyle = 'rgba(40,8,12,0.94)'; ctx.strokeStyle = '#FF6A5A'; ctx.lineWidth = 8; ctx.beginPath(); ctx.roundRect(x - 300, y - 330, 600, 660, 36); ctx.fill(); ctx.stroke(); ctx.restore();
      api.texto('RECOMPENSA', x, y - 250, 62, { cor: '#FF8A7A' });
      ctx.save(); ctx.beginPath(); ctx.roundRect(x - 140, y - 200, 280, 280, 20); ctx.clip(); ctx.fillStyle = '#1A0A10'; ctx.fillRect(x - 140, y - 200, 280, 280); close(api, { ...TEOG, pose: 'parado', expressao: 'neutro' }, x, y - 40, 310, {}); ctx.restore();
      api.texto('R$ 5.000', x, y + 160, 86, { cor: '#FFE680' }); api.texto('HOMEM-FERA VIVO', x, y + 250, 46);
    });
  }
  // olho de frente em raio-X (pupila abrindo)
  function olhoFrente(ctx, cx, cy, R, pupila, t) {
    ctx.save(); ctx.lineWidth = 8; ctx.strokeStyle = '#7FE6FF'; ctx.fillStyle = 'rgba(120,230,255,0.10)';
    ctx.beginPath(); ctx.moveTo(cx - R * 1.6, cy); ctx.quadraticCurveTo(cx, cy - R * 1.25, cx + R * 1.6, cy); ctx.quadraticCurveTo(cx, cy + R * 1.25, cx - R * 1.6, cy); ctx.closePath(); ctx.fill(); ctx.stroke();
    const g = ctx.createRadialGradient(cx, cy, R * 0.1, cx, cy, R * 0.8); g.addColorStop(0, '#9A6A3A'); g.addColorStop(1, '#4A2A14'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(cx, cy, R * 0.8, 0, TAU); ctx.fill();
    ctx.strokeStyle = 'rgba(255,220,170,0.35)'; ctx.lineWidth = 3; for (let i = 0; i < 28; i++) { const a = (i / 28) * TAU; ctx.beginPath(); ctx.moveTo(cx + Math.cos(a) * R * 0.3, cy + Math.sin(a) * R * 0.3); ctx.lineTo(cx + Math.cos(a) * R * 0.76, cy + Math.sin(a) * R * 0.76); ctx.stroke(); }
    ctx.fillStyle = '#050208'; ctx.beginPath(); ctx.arc(cx, cy, R * (0.16 + 0.5 * pupila), 0, TAU); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,0.9)'; ctx.beginPath(); ctx.ellipse(cx - R * 0.25, cy - R * 0.25, R * 0.1, R * 0.06, -0.5, 0, TAU); ctx.fill();
    // setas mostrando a pupila abrindo
    if (pupila > 0.1) { ctx.strokeStyle = '#FFE680'; ctx.fillStyle = '#FFE680'; ctx.lineWidth = 6; for (const sd of [-1, 1]) { const x0 = cx + sd * R * (0.2 + 0.5 * pupila), x1 = x0 + sd * 70; ctx.beginPath(); ctx.moveTo(x0 + sd * 10, cy); ctx.lineTo(x1, cy); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x1 + sd * 18, cy); ctx.lineTo(x1, cy - 14); ctx.lineTo(x1, cy + 14); ctx.closePath(); ctx.fill(); } }
    ctx.restore();
  }
  // retina: cones (coloridos) apagando, bastonetes (cinza) acendendo
  function retina(ctx, x0, y0, w, cones, bast, t) {
    ctx.save(); const n = 14, dx = w / n;
    for (let i = 0; i < n; i++) {
      const x = x0 + dx * (i + 0.5), cone = i % 3 === 1;
      if (cone) { const cor = ['#FF5A5A', '#5AE06A', '#5A8AFF'][Math.floor(i / 3) % 3]; ctx.globalAlpha = 0.25 + 0.75 * cones; ctx.fillStyle = cor; ctx.beginPath(); ctx.moveTo(x - dx * 0.3, y0 + 220); ctx.lineTo(x, y0 + 60); ctx.lineTo(x + dx * 0.3, y0 + 220); ctx.closePath(); ctx.fill(); if (cones > 0.4) Valdor.brilhoRadial(ctx, x, y0 + 140, 60, '255,240,200', 0.4 * cones); }
      else { ctx.globalAlpha = 1; ctx.fillStyle = `rgba(200,210,230,${0.25 + 0.75 * bast})`; ctx.beginPath(); ctx.roundRect(x - dx * 0.22, y0 + 20, dx * 0.44, 200, dx * 0.2); ctx.fill(); if (bast > 0.3) Valdor.brilhoRadial(ctx, x, y0 + 100, 70, '200,220,255', 0.45 * bast * (0.8 + 0.2 * Math.sin(t * 4 + i))); }
    }
    ctx.globalAlpha = 1; ctx.font = '800 38px Inter'; ctx.textAlign = 'center'; ctx.fillStyle = '#FFB0A0'; ctx.fillText('CONES (COR)', x0 + w * 0.27, y0 + 290); ctx.fillStyle = '#D0DCF0'; ctx.fillText('BASTONETES (ESCURO)', x0 + w * 0.72, y0 + 290);
    ctx.restore();
  }
  // "FIM DE JOGO" (pedido do autor): placa de fim de jogo em cima de quem é derrotado e some; tam = escala
  function fimDeJogo(ctx, x, y, k, tam = 1) {
    if (k <= 0) return; ctx.save(); ctx.translate(x, y); const e = k < 0.3 ? 0.5 + 0.7 * (k / 0.3) : 1.2 - 0.2 * Math.min(1, (k - 0.3) / 0.2); ctx.scale(e * tam, e * tam); ctx.globalAlpha = Math.min(1, k * 2);
    ctx.fillStyle = 'rgba(14,4,8,0.9)'; ctx.strokeStyle = '#FF3A3A'; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(-190, -46, 380, 84, 12); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(255,90,90,0.35)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.roundRect(-180, -36, 360, 64, 8); ctx.stroke();
    ctx.font = '900 46px Inter'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineWidth = 8; ctx.strokeStyle = '#3A0006'; ctx.strokeText('FIM DE JOGO', 0, -3); ctx.fillStyle = '#FF4A4A'; ctx.fillText('FIM DE JOGO', 0, -3);
    ctx.fillStyle = 'rgba(255,255,255,0.18)'; for (let i = -30; i < 30; i += 6) ctx.fillRect(-180, i, 360, 2); // linhas de tela antiga
    ctx.restore();
  }
  // ---------- corrente de prata 3D (elos de verdade, ver tipo 'corrente' no valdor-3d.js) ----------
  // caminho: da mão até a ponta, numa curva (bézier quadrática de A até B passando perto de C); n pontos
  const curva3 = (A, C, B, n = 40) => Array.from({ length: n + 1 }, (_, i) => { const u = i / n, a = (1 - u) * (1 - u), b = 2 * (1 - u) * u, c = u * u; return [a * A[0] + b * C[0] + c * B[0], a * A[1] + b * C[1] + c * B[1], a * A[2] + b * C[2] + c * B[2]]; });
  const compr = (pts) => pts.reduce((L, p, i) => (i ? L + Math.hypot(p[0] - pts[i - 1][0], p[1] - pts[i - 1][1], p[2] - pts[i - 1][2]) : 0), 0);
  // hélice em volta do corpo (de cima para baixo), começando do lado esquerdo; a frente (z menor) fica para a câmera
  const helice = (cx, cz, r, y0, y1, voltas, n = 120) => Array.from({ length: n + 1 }, (_, i) => { const u = i / n, a = -Math.PI / 2 + u * voltas * TAU, rr = r * (1 + 0.04 * Math.sin(u * 23)); return [cx + rr * Math.sin(a), mix(y0, y1, u), cz - rr * 0.8 * Math.cos(a)]; });
  const H5 = [[2.2, 6.8, 0], [-2.3, 6.3, 1], [2.5, 3.8, 3], [-1.6, 8.4, 2]];   // caçadores em volta: [x, z, variante]
  const POSE_RAPEL = { braco_d: 165, antebraco_d: -10, braco_e: -165, antebraco_e: 10, coxa_d: -30, canela_d: 40, coxa_e: -20, canela_e: 30, tronco: -10 };  // =====================================================================================================
  // ======================================== PARTE 6 ====================================================
  // =====================================================================================================
  const LOBO6 = { fabrica: 'criarTeoLobisomem', registroPoses: 'TEO_LOBISOMEM_POSES' };
  const fera = (r, extra = {}) => ({ ...LOBO6, vista: r.vista, pose: r.pose, expressao: r.expressao, ...extra });
  const MOV = () => window.FERA_MOV;
  const MAE = { fabrica: 'criarMae', registroPoses: 'POSES_PADRAO' }, ANUN = { fabrica: 'criarAnunciador', registroPoses: 'POSES_PADRAO' };
  const DAVIR = { fabrica: 'criarDavi', registroPoses: 'POSES_PADRAO' };
  const PUB = (v) => ({ fabrica: 'criarPublico', opcoes: { variante: v }, registroPoses: 'POSES_PADRAO' });
  const LUZ_FOGO = { lado: 1, forca: 1.0, cor: 'rgb(255,180,100)', sombra: 1.0 }, LUZ_DIA = { lado: 1, forca: 0.85, cor: 'rgb(255,240,205)', sombra: 0.85 };
  const QUENTE = 'rgba(255,140,60,0.1)';
  // ===== DIREÇÃO v2 (referências): câmera sempre viva, expressão mudando no plano, ombro em primeiro plano =====
  // movimento da câmera no plano: o enquadramento escrito é o do MEIO; ela gira em volta do assunto, aproxima e sobe/desce.
  // o.mov = { orbita (rad), empurra (fração da distância; negativo = afasta/revela), sobe (m), dist (m até o assunto) } | false
  function movCam(api, c, o) {
    const h = Math.sin((api.dur || 1) * 12.9898) * 43758.5453, sem = (h - Math.floor(h)) * 2 - 1;
    const m = o.mov === false ? null : { orbita: 0.14 * (sem > 0 ? 1 : -1), empurra: 0.1, sobe: 0.08 * (sem > 0.5 ? -1 : 1), dist: 4, ...(o.mov || {}) };
    if (m && api.dur) { const r = api.ease.suave(cl(api.u / api.dur)) - 0.5, D = m.dist, y0 = c.yaw || 0, px = c.x + Math.sin(y0) * D, pz = c.z + Math.cos(y0) * D, yaw = y0 + m.orbita * r, Dd = D * (1 - m.empurra * r);
      c.x = px - Math.sin(yaw) * Dd; c.z = pz - Math.cos(yaw) * Dd; c.yaw = yaw; c.y += m.sobe * r; }
    return api.camera(c);
  }
  const camCid = (api, o) => { window.MUNDO_3D = 'cidade'; return movCam(api, { f: 1100, x: 0, y: 1.55, z: 0, cy: 900, nevoa: V().nevoa(0, true, 'cidade'), ...o }, o); };
  const camFos = (api, o) => { window.MUNDO_3D = 'fosso'; return movCam(api, { f: 1150, x: 0, y: 1.5, z: 6.6, cy: 960, nevoa: V().nevoa(1, false, 'fosso'), ...o }, o); };
  // expressão ao longo do plano: chaves [[segundo, 'nome' | {objeto}], ...] com transição suave (sobrancelha, pálpebra, boca, olhar)
  function exprTempo(u, chaves, base = window.EXPRESSOES_PADRAO) {
    const obj = (e) => JSON.parse(JSON.stringify(typeof e === 'string' ? base[e] : e));
    if (u <= chaves[0][0]) return obj(chaves[0][1]);
    for (let i = 0; i < chaves.length - 1; i++) { const [t0, e0] = chaves[i], [t1, e1] = chaves[i + 1]; if (u > t1) continue;
      const k0 = cl((u - t0) / Math.min(0.35, t1 - t0)), k = k0 * k0 * (3 - 2 * k0), a = obj(e0), b = obj(e1);
      const num = (x, y) => (x === undefined ? y : y === undefined ? x : x + (y - x) * k);
      const out = { ...(k < 0.5 ? a : b) };
      out.palpebra = num(a.palpebra, b.palpebra); out.pupila = num(a.pupila, b.pupila);
      if (a.olhar || b.olhar) { const oa = a.olhar || [0, 0], ob = b.olhar || [0, 0]; out.olhar = [num(oa[0], ob[0]), num(oa[1], ob[1])]; }
      if (a.sobrancelha || b.sobrancelha) { const sa = a.sobrancelha || {}, sb = b.sobrancelha || {}; out.sobrancelha = { ...(k < 0.5 ? sa : sb), y: num(sa.y || 0, sb.y || 0), ang: num(sa.ang || 0, sb.ang || 0) }; }
      if (a.boca && b.boca && a.boca.tipo === b.boca.tipo) out.boca = { ...b.boca, abertura: num(a.boca.abertura, b.boca.abertura), curva: num(a.boca.curva, b.boca.curva), largura: num(a.boca.largura, b.boca.largura) };
      return out; }
    return obj(chaves[chaves.length - 1][1]);
  }
  // ombro/cabeça de alguém em primeiro plano, de costas e desfocado (enquadramento por cima do ombro)
  function ombro(api, item, x, y, Hpx, o = {}) {
    const C = api.camada(), g = C.getContext('2d'), ctx0 = api.ctx;
    window.desenharItem(g, { ...item, vista: 'costas', pose: { cabeca: 4, braco_d: -8, braco_e: 8 }, expressao: 'neutro' }, x, y + Hpx * 5.0, Hpx * 5.6);
    g.globalCompositeOperation = 'source-atop'; g.fillStyle = `rgba(10,6,4,${o.escurece === undefined ? 0.45 : o.escurece})`; g.fillRect(0, 0, W, H);
    return C;
  }
  const cid = (ctx, api, cam, ents, o = {}) => noite(ctx, api, cam, ents, { dia: true, bokeh: 3, ...o });
  const fos = (ctx, api, cam, ents, o = {}) => noite(ctx, api, cam, ents, { dia: true, bokeh: 3, forca: 0.25, ...o, cena: { publico: 0.6, semPoste: true, ...(o.cena || {}) } });
  const POSTE = () => [V().FOS.poste.x, 1.35, V().FOS.poste.z];
  const scr = (cam, P) => { const q = cam.p(P[0], P[1], P[2]); return [q.x, q.y]; };
  // corrente de prata da fera: do poste até o pescoço e os pulsos; fumaça onde a prata encosta no pelo
  function correntesFera(ctx, api, cam, rig, o = {}) {
    if (!rig || !rig.pontoMundo || o.k === 0) return;
    const p = scr(cam, POSTE()), t = api.t, alvos = [rig.pontoMundo('pescoco', [0, -0.2]), rig.pontoMundo('mao_d', [0, 0.05]), rig.pontoMundo('mao_e', [0, 0.05])];
    for (const a of alvos) { corrente(ctx, p, [a.x, a.y], t, 1, o.tam || 12); if (o.fumaca !== false) Noite.fumaca(ctx, a.x, a.y - 10, 26 + 10 * Math.sin(t * 3), t, 0.5); }
    if (o.gelo) for (const a of alvos) { ctx.save(); ctx.strokeStyle = `rgba(200,240,255,${0.8 * o.gelo})`; ctx.lineWidth = 16; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(a.x, a.y); ctx.stroke(); ctx.restore(); }
  }
  // cartaz do homem-fera em 2D (de perto): papel velho, retrato da fera, preço; o.rasga 0..1 rasga ao meio
  function cartazFera(ctx, api, x, y, s, rot = 0, o = {}) {
    const w = 520 * s, h = 730 * s, rasga = o.rasga || 0;
    const metade = (lado) => {
      ctx.save(); ctx.translate(x, y); ctx.rotate(rot + lado * rasga * 0.35); ctx.translate(lado * rasga * 90 * s, rasga * 40 * s);
      ctx.beginPath(); if (lado < 0) { ctx.moveTo(-w / 2, -h / 2); ctx.lineTo(0, -h / 2); for (let i = 0; i <= 12; i++) ctx.lineTo((i % 2 ? 14 : -10) * s * (rasga > 0 ? 1 : 0), -h / 2 + (h * i) / 12); ctx.lineTo(-w / 2, h / 2); }
      else { ctx.moveTo(w / 2, -h / 2); ctx.lineTo(0, -h / 2); for (let i = 0; i <= 12; i++) ctx.lineTo((i % 2 ? 14 : -10) * s * (rasga > 0 ? 1 : 0), -h / 2 + (h * i) / 12); ctx.lineTo(w / 2, h / 2); }
      ctx.closePath(); ctx.clip();
      ctx.fillStyle = '#EDDDB0'; ctx.fillRect(-w / 2, -h / 2, w, h);
      for (let i = 0; i < 18; i++) { ctx.fillStyle = `rgba(150,110,60,${0.05 + rnd(i) * 0.06})`; ctx.beginPath(); ctx.ellipse((rnd(i + 3) - 0.5) * w, (rnd(i + 7) - 0.5) * h, 40 * s + rnd(i) * 60 * s, 30 * s, rnd(i) * 3, 0, TAU); ctx.fill(); }
      ctx.strokeStyle = '#6A2A1E'; ctx.lineWidth = 8 * s; ctx.strokeRect(-w / 2 + 22 * s, -h / 2 + 22 * s, w - 44 * s, h - 44 * s);
      ctx.textAlign = 'center'; ctx.fillStyle = '#3A1E14'; ctx.font = `900 ${50 * s}px Inter`; ctx.fillText('VENÇA O', 0, -h / 2 + 90 * s); ctx.font = `900 ${62 * s}px Inter`; ctx.fillText('HOMEM-FERA', 0, -h / 2 + 152 * s);
      ctx.fillStyle = '#D9C49A'; ctx.fillRect(-w / 2 + 70 * s, -h / 2 + 175 * s, w - 140 * s, 300 * s);
      ctx.save(); ctx.beginPath(); ctx.rect(-w / 2 + 72 * s, -h / 2 + 177 * s, w - 144 * s, 296 * s); ctx.clip(); ctx.setTransform(ctx.getTransform());
      window.desenharItem(ctx, { ...LOBO6, pose: 'rugindo', expressao: 'rugido' }, 0, -h / 2 + 860 * s, 760 * s);
      ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = 'rgba(230,200,150,0.35)'; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.restore();
      ctx.strokeStyle = '#3A1E14'; ctx.lineWidth = 5 * s; ctx.strokeRect(-w / 2 + 70 * s, -h / 2 + 175 * s, w - 140 * s, 300 * s);
      ctx.fillStyle = '#B0281E'; ctx.font = `900 ${58 * s}px Inter`; ctx.fillText('LEVE R$ 5.000', 0, -h / 2 + 548 * s);
      ctx.fillStyle = '#3A1E14'; ctx.font = `800 ${40 * s}px Inter`; ctx.fillText('LUTA: R$ 100', 0, -h / 2 + 600 * s);
      ctx.font = `900 ${46 * s}px Inter`; ctx.fillText('O FOSSO', 0, -h / 2 + 656 * s);
      ctx.font = `700 ${19 * s}px Inter`; ctx.fillStyle = '#5A3A2A'; ctx.fillText('ENTRADA: SÓ QUEM OUVE ENCONTRA.', 0, -h / 2 + 690 * s);
      ctx.restore();
    };
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 30; ctx.restore();
    metade(-1); metade(1);
  }
  // painel escuro com borda (estilo visor do jogo)
  function visor(ctx, x, y, w, h, cor = '#FFD27A', k = 1) { if (k <= 0) return; ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(14,10,20,0.88)'; ctx.strokeStyle = cor; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, 26); ctx.fill(); ctx.stroke(); ctx.restore(); }
  function selo(ctx, api, x, y, txt, k, cor = AMARELO, tam = 54) { if (k <= 0) return; zoomEm(ctx, x, y, k, () => { ctx.save(); ctx.rotate(0); const w = Math.min(980, txt.length * tam * 0.62 + 80); ctx.fillStyle = 'rgba(20,10,4,0.9)'; ctx.strokeStyle = cor; ctx.lineWidth = 6; ctx.beginPath(); ctx.roundRect(x - w / 2, y - tam * 0.9, w, tam * 1.8, 22); ctx.fill(); ctx.stroke(); ctx.restore(); api.texto(txt, x, y + tam * 0.05, tam, { cor }); }); }
  // chuvisco de TV (o capacete sendo tirado)
  function chuvisco(ctx, k, t) { if (k <= 0) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = k; for (let i = 0; i < 2600; i++) { const v = Math.floor(rnd(i + Math.floor(t * 30) * 7.1) * 255); ctx.fillStyle = `rgb(${v},${v},${v})`; ctx.fillRect(rnd(i * 3.3 + t) * W, rnd(i * 1.7 + t * 2) * H, 8, 4); } for (let j = 0; j < 6; j++) { const y = rnd(j + Math.floor(t * 12)) * H; ctx.fillStyle = 'rgba(255,255,255,0.25)'; ctx.fillRect(0, y, W, 6 + rnd(j) * 20); } ctx.restore(); }
  // quarto real do Davi (o mesmo da Parte 1)
  function quarto6(ctx, api, camOpts, o = {}) {
    const camada = api.camada(), g = camada.getContext('2d');
    const cam = api.camera({ f: 1100, x: 0, y: 1.3, z: -0.4, cy: 900, nevoa: Cenarios3D.quarto.nevoa, ...camOpts });
    Cenarios3D.quarto.desenhar(g, cam, { t: api.t, portaAberta: o.portaAberta || 0 });
    g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'multiply'; g.fillStyle = '#7A7A98'; g.fillRect(0, 0, W, H); g.restore();
    if (o.desfoque) api.desfocar(camada, o.desfoque); else ctx.drawImage(camada, 0, 0);
    return cam;
  }
  // raio-X do som: partículas do ar (espalhadas) x da pedra (coladas), com a onda passando
  function particulas(ctx, x0, y0, w, h, n, passo, onda, cor) {
    ctx.save(); ctx.beginPath(); ctx.roundRect(x0, y0, w, h, 24); ctx.clip();
    ctx.fillStyle = 'rgba(10,30,60,0.6)'; ctx.fillRect(x0, y0, w, h);
    const cols = Math.floor(w / passo), lins = Math.floor(h / passo);
    for (let i = 0; i < cols; i++) for (let j = 0; j < lins; j++) {
      if (n < 1 && rnd(i * 31 + j * 7) > n) continue;
      const bx = x0 + (i + 0.5) * passo + (n < 1 ? (rnd(i + j * 13) - 0.5) * passo * 0.8 : 0), by = y0 + (j + 0.5) * passo + (n < 1 ? (rnd(i * 5 + j) - 0.5) * passo * 0.8 : 0);
      const d = bx - (x0 + onda * w), emp = Math.exp(-(d * d) / (2 * (passo * 1.2) ** 2));
      ctx.fillStyle = emp > 0.3 ? '#FFE680' : cor; ctx.beginPath(); ctx.arc(bx + emp * passo * 0.35, by, passo * 0.28, 0, TAU); ctx.fill();
    }
    ctx.restore(); ctx.strokeStyle = cor; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(x0, y0, w, h, 24); ctx.stroke();
  }
  function domino(ctx, x0, y, n, passo, k) {
    for (let i = 0; i < n; i++) { const kk = cl(k * (n + 4) - i), a = kk * 1.15, x = x0 + i * passo; ctx.save(); ctx.translate(x + 20, y); ctx.rotate(a); ctx.fillStyle = kk > 0 && kk < 1 ? '#FFE680' : '#E8EEF8'; ctx.strokeStyle = '#1A2440'; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(-20, -150, 40, 150, 8); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#1A2440'; ctx.beginPath(); ctx.arc(0, -110, 6, 0, TAU); ctx.arc(0, -40, 6, 0, TAU); ctx.fill(); ctx.restore(); }
  }
  function fundoCiencia(ctx) { const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0A1430'); g.addColorStop(1, '#04060E'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.strokeStyle = 'rgba(120,200,255,0.07)'; ctx.lineWidth = 2; for (let x = 0; x < W; x += 60) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); } for (let y = 0; y < H; y += 60) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); } }
  const LUTAX = 1.4; // onde o Davi fica na arena
  const LUZ_QUARTO = { lado: 1, forca: 0.7, cor: 'rgb(150,190,255)', sombra: 1 };

  // ============================ PARTE 7 · "Cinco minutos" ============================
  const CRUZA = { braco_d: 15, antebraco_d: -110, braco_e: -15, antebraco_e: 110 };        // braços cruzados (mãe)
  const SEGURA = { braco_d: 12, antebraco_d: -70, braco_e: -12, antebraco_e: 70 };          // mãos juntas na barriga (segurando algo)
  const MAE7 = (pose, ex, o = {}) => ({ ...MAE, opcoes: { nota: !!o.nota, capacete: !!o.capacete }, pose, expressao: ex, ...(o.fala ? { voz: 'mae' } : {}) });
  const DAVI7 = (pose, ex, o = {}) => ({ ...DAVIR, pose, expressao: ex, ...(o.fala ? { voz: 'davi' } : {}) });
  const ARENA_D = [0.3, 11.2];                       // onde o Davi está dormindo na areia
  const FERA_P = [0.0, 12.5];                        // a fera de pé, protegendo
  const fmt = (s) => { s = Math.max(0, Math.ceil(s)); return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); };
  // cronômetro digital vermelho (o tempo que a mãe deu)
  function cronometro(ctx, api, x, y, seg, k = 1, tam = 120) {
    if (k <= 0) return; zoomEm(ctx, x, y, k, () => {
      const w = tam * 3.5, h = tam * 1.45; ctx.save(); ctx.fillStyle = 'rgba(16,4,6,0.92)'; ctx.strokeStyle = '#FF5A4A'; ctx.lineWidth = 6; ctx.shadowColor = 'rgba(255,60,40,0.7)'; ctx.shadowBlur = 30;
      ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, 26); ctx.fill(); ctx.stroke(); ctx.restore();
      api.texto(fmt(seg), x, y + tam * 0.06, tam, { cor: '#FF6A5A' });
    });
  }
  // etiqueta pequena de canto ("VIDA REAL" / "NO JOGO")
  function tag(ctx, x, y, txt, cor) { ctx.save(); ctx.font = '900 34px Inter'; const w = ctx.measureText(txt).width + 44; ctx.fillStyle = 'rgba(10,8,14,0.78)'; ctx.strokeStyle = cor; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(x, y, w, 58, 29); ctx.fill(); ctx.stroke(); ctx.fillStyle = cor; ctx.textBaseline = 'middle'; ctx.fillText(txt, x + 22, y + 30); ctx.restore(); }
  // tela dividida: cima() e baixo() desenham o quadro inteiro; pega a faixa do meio (960 px) de cada um
  function dividir(ctx, api, cima, baixo, o = {}) {
    cima(); const A = api.camada(); A.getContext('2d').drawImage(ctx.canvas, 0, 0);
    baixo(); const B = api.camada(); B.getContext('2d').drawImage(ctx.canvas, 0, 0);
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
    ctx.drawImage(A, 0, o.oa === undefined ? 480 : o.oa, W, 960, 0, 0, W, 960); ctx.drawImage(B, 0, o.ob === undefined ? 480 : o.ob, W, 960, 0, 960, W, 960);
    ctx.fillStyle = '#0A0608'; ctx.fillRect(0, 952, W, 16); ctx.restore();
  }
  // gotas de suor escorrendo da testa
  function suor(ctx, rig, t, k = 1) {
    if (!rig || !rig.pontoMundo || k <= 0) return; const u = rig.escalaPx;
    for (let i = 0; i < 3; i++) { const f = (t * 0.5 + i * 0.37) % 1, p = rig.pontoMundo('cabeca', [(i - 1) * 0.28, -0.62 + f * 0.35]);
      ctx.save(); ctx.globalAlpha = k * (1 - f * 0.6); ctx.fillStyle = 'rgba(190,230,255,0.9)'; ctx.strokeStyle = 'rgba(40,80,120,0.8)'; ctx.lineWidth = u * 0.012; const r = u * 0.045;
      ctx.beginPath(); ctx.moveTo(p.x, p.y - r * 1.8); ctx.quadraticCurveTo(p.x + r, p.y - r * 0.2, p.x, p.y + r); ctx.quadraticCurveTo(p.x - r, p.y - r * 0.2, p.x, p.y - r * 1.8); ctx.fill(); ctx.stroke(); ctx.restore(); }
  }
  // capacete de VR (3D) no colo / na mão
  const capacete = (ctx, x, y, larg, o = {}) => window.CapaceteVR && CapaceteVR.desenhar(ctx, x, y, larg, { yaw: -0.5, pitch: 0.15, rolo: 0.1, luz: 0.25, ...o });
  // a nota fiscal da compra da Parte 1
  function notaFiscal(ctx, api, x, y, s, ang, k = 1) {
    if (k <= 0) return; const w = 430 * s, h = 640 * s;
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(k, k);
    ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 30 * s; ctx.fillStyle = '#F6F2E8';
    ctx.beginPath(); ctx.moveTo(-w / 2, -h / 2); for (let i = 0; i <= 14; i++) ctx.lineTo(-w / 2 + (w * i) / 14, -h / 2 + (i % 2 ? 10 : 0) * s); ctx.lineTo(w / 2, h / 2); for (let i = 14; i >= 0; i--) ctx.lineTo(-w / 2 + (w * i) / 14, h / 2 - (i % 2 ? 10 : 0) * s); ctx.closePath(); ctx.fill(); ctx.shadowBlur = 0;
    ctx.textAlign = 'center'; ctx.fillStyle = '#2A2A32'; ctx.font = `900 ${30 * s}px Inter`; ctx.fillText('LOJA VALDOR', 0, -h / 2 + 60 * s);
    ctx.font = `600 ${18 * s}px Inter`; ctx.fillText('COMPROVANTE DE COMPRA', 0, -h / 2 + 90 * s);
    ctx.strokeStyle = '#8A8A96'; ctx.setLineDash([6 * s, 6 * s]); ctx.lineWidth = 2 * s; ctx.beginPath(); ctx.moveTo(-w / 2 + 24 * s, -h / 2 + 112 * s); ctx.lineTo(w / 2 - 24 * s, -h / 2 + 112 * s); ctx.stroke(); ctx.setLineDash([]);
    ctx.textAlign = 'left'; ctx.font = `700 ${21 * s}px Inter`;
    [['Escudo comum', '1.230,00'], ['Anel de faísca', '2.100,00'], ['Luvas do conjurador', '3.600,00'], ['Pacote de poções', '1.500,00']].forEach(([a, b], i) => { const yy = -h / 2 + (160 + i * 46) * s; ctx.fillStyle = '#3A3A44'; ctx.fillText(a, -w / 2 + 30 * s, yy); ctx.textAlign = 'right'; ctx.fillText(b, w / 2 - 30 * s, yy); ctx.textAlign = 'left'; });
    ctx.strokeStyle = '#2A2A32'; ctx.lineWidth = 3 * s; ctx.beginPath(); ctx.moveTo(-w / 2 + 24 * s, -h / 2 + 370 * s); ctx.lineTo(w / 2 - 24 * s, -h / 2 + 370 * s); ctx.stroke();
    ctx.textAlign = 'center'; ctx.font = `900 ${26 * s}px Inter`; ctx.fillStyle = '#2A2A32'; ctx.fillText('TOTAL', 0, -h / 2 + 420 * s);
    ctx.font = `900 ${62 * s}px Inter`; ctx.fillStyle = '#C0281E'; ctx.fillText('R$ 8.430,00', 0, -h / 2 + 492 * s);
    for (let i = 0; i < 26; i++) { ctx.fillStyle = '#2A2A32'; ctx.fillRect(-w / 2 + 50 * s + i * 13 * s, -h / 2 + 540 * s, (i % 3 ? 5 : 9) * s, 56 * s); }
    ctx.restore();
  }
  // raio-X do corpo do Davi (janela do scanner sobre o tronco): costelas, pulmões, coração, rins, suprarrenais e veias
  //   o = { scan (0..1 até onde o scanner desceu), adren (0..1 glândulas acesas), sangue (0..1 adrenalina correndo), bpm, resp (0..1), pernas (0..1) }
  function raioXTronco(ctx, api, rig, o = {}) {
    if (!rig || !rig.pontoMundo) return; const u = rig.escalaPx, t = api.t;
    const top = rig.pontoMundo('tronco', [0, -1.35]), base = rig.pontoMundo('quadril', [0, 0.1]), cx = (top.x + base.x) / 2;
    const x0 = cx - 1.05 * u, x1 = cx + 1.05 * u, y0 = top.y, y1 = base.y + 0.2 * u, yScan = y0 + (y1 - y0) * cl(o.scan === undefined ? 1 : o.scan);
    ctx.save(); ctx.beginPath(); ctx.roundRect(x0, y0, x1 - x0, yScan - y0, 0.12 * u); ctx.clip();
    const g = ctx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, 'rgba(8,24,60,0.94)'); g.addColorStop(1, 'rgba(4,12,34,0.94)'); ctx.fillStyle = g; ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
    const L = (y) => y0 + (y1 - y0) * y, rx = (f) => cx + f * u;
    // pulmões
    const resp = 1 + 0.06 * Math.sin(t * (o.resp ? 9 : 3)) * (o.resp || 0.4);
    for (const s of [-1, 1]) { ctx.save(); ctx.translate(rx(s * 0.42), L(0.3)); ctx.scale(resp, resp); ctx.fillStyle = 'rgba(255,150,170,0.28)'; ctx.strokeStyle = 'rgba(255,190,210,0.75)'; ctx.lineWidth = u * 0.025; ctx.beginPath(); ctx.ellipse(0, 0, 0.36 * u, 0.62 * u, s * 0.12, 0, TAU); ctx.fill(); ctx.stroke(); ctx.restore(); }
    // costelas e coluna
    ctx.strokeStyle = 'rgba(190,230,255,0.8)'; ctx.lineWidth = u * 0.035; ctx.lineCap = 'round';
    for (let i = 0; i < 6; i++) { const y = L(0.1 + i * 0.075); for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(cx, y); ctx.quadraticCurveTo(rx(s * 0.9), y - 0.05 * u, rx(s * 0.82), y + 0.22 * u); ctx.stroke(); } }
    for (let i = 0; i < 12; i++) { ctx.fillStyle = 'rgba(200,235,255,0.85)'; ctx.beginPath(); ctx.roundRect(cx - 0.07 * u, L(0.05 + i * 0.075), 0.14 * u, 0.055 * u, 0.02 * u); ctx.fill(); }
    // veias (com adrenalina correndo)
    const veias = [[[cx + 0.15 * u, L(0.36)], [rx(0.6), L(0.55)], [rx(0.75), L(1.05)]], [[cx + 0.15 * u, L(0.36)], [rx(-0.5), L(0.6)], [rx(-0.7), L(1.05)]], [[cx + 0.15 * u, L(0.36)], [rx(0.1), L(0.75)], [rx(-0.15), L(1.05)]]];
    ctx.strokeStyle = 'rgba(255,90,90,0.55)'; ctx.lineWidth = u * 0.04; for (const v of veias) { ctx.beginPath(); ctx.moveTo(...v[0]); ctx.quadraticCurveTo(...v[1], ...v[2]); ctx.stroke(); }
    if (o.sangue > 0) for (const v of veias) for (let i = 0; i < 7; i++) { const f = (t * 0.9 + i / 7) % 1; if (f > o.sangue * 1.05) continue; const a = 1 - f, b = f, x = a * a * v[0][0] + 2 * a * b * v[1][0] + b * b * v[2][0], y = a * a * v[0][1] + 2 * a * b * v[1][1] + b * b * v[2][1];
      ctx.fillStyle = '#FFE14A'; ctx.shadowColor = '#FFD000'; ctx.shadowBlur = 12; ctx.beginPath(); ctx.arc(x, y, 0.05 * u, 0, TAU); ctx.fill(); ctx.shadowBlur = 0; }
    // coração (bate no ritmo do bpm)
    const bpm = o.bpm || 70, fb = (t * bpm / 60) % 1, bate = 1 + 0.16 * Math.exp(-fb * 9) + 0.08 * Math.exp(-Math.max(0, fb - 0.18) * 12) * (fb > 0.18 ? 1 : 0);
    ctx.save(); ctx.translate(rx(0.16), L(0.36)); ctx.scale(bate, bate); ctx.rotate(-0.25); const hs = 0.3 * u;
    ctx.fillStyle = '#E8344E'; ctx.shadowColor = 'rgba(255,60,80,0.8)'; ctx.shadowBlur = 24; ctx.beginPath(); ctx.moveTo(0, hs * 0.9); ctx.bezierCurveTo(-hs * 1.3, 0, -hs * 0.7, -hs, 0, -hs * 0.4); ctx.bezierCurveTo(hs * 0.7, -hs, hs * 1.3, 0, 0, hs * 0.9); ctx.fill(); ctx.restore();
    // rins e suprarrenais (as glândulas que soltam a adrenalina)
    for (const s of [-1, 1]) { const kx = rx(s * 0.38), ky = L(0.74);
      ctx.fillStyle = 'rgba(200,110,90,0.55)'; ctx.strokeStyle = 'rgba(255,180,160,0.8)'; ctx.lineWidth = u * 0.02; ctx.beginPath(); ctx.ellipse(kx, ky, 0.13 * u, 0.22 * u, s * 0.2, 0, TAU); ctx.fill(); ctx.stroke();
      const ad = o.adren || 0, pul = ad > 0 ? 0.8 + 0.2 * Math.sin(t * 14) : 0; ctx.save(); ctx.translate(kx - s * 0.02 * u, ky - 0.24 * u); if (ad > 0) { ctx.shadowColor = '#FFD000'; ctx.shadowBlur = 40 * ad; }
      ctx.fillStyle = ad > 0 ? `rgba(255,${200 + 40 * pul},60,${0.5 + 0.5 * ad})` : 'rgba(220,190,120,0.6)'; ctx.beginPath(); ctx.moveTo(-0.11 * u, 0.06 * u); ctx.lineTo(0, -0.1 * u); ctx.lineTo(0.11 * u, 0.06 * u); ctx.closePath(); ctx.fill(); ctx.restore(); }
    ctx.restore();
    // linha do scanner + moldura
    ctx.save(); ctx.strokeStyle = 'rgba(120,210,255,0.9)'; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(x0, y0, x1 - x0, Math.max(1, yScan - y0), 0.12 * u); ctx.stroke();
    if ((o.scan === undefined ? 1 : o.scan) < 1) { ctx.shadowColor = '#7FE0FF'; ctx.shadowBlur = 30; ctx.fillStyle = '#BFF0FF'; ctx.fillRect(x0 - 30, yScan - 3, x1 - x0 + 60, 6); }
    ctx.restore();
    // músculos das pernas acendendo
    if (o.pernas > 0) for (const p of ['coxa_d', 'coxa_e', 'canela_d', 'canela_e']) { const q = rig.pontoMundo(p, [0, 0.5]); Valdor.brilhoRadial(ctx, q.x, q.y, 0.55 * u, '255,200,60', 0.6 * o.pernas * (0.8 + 0.2 * Math.sin(t * 12))); }
    return { cx, y0, y1, u, coracao: [rx(0.16), L(0.36)], adren: [rx(0.38), L(0.5)] };
  }
  // seta + rótulo apontando um órgão
  function rotulo(ctx, api, de, para, txt, k, cor = AMARELO) { if (k <= 0) return; ctx.save(); ctx.globalAlpha = k; ctx.strokeStyle = cor; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(...de); ctx.lineTo(de[0] + (para[0] - de[0]) * k, de[1] + (para[1] - de[1]) * k); ctx.stroke(); ctx.restore(); zoomEm(ctx, para[0], para[1], k, () => { ctx.save(); ctx.font = '900 46px Inter'; const w = ctx.measureText(txt).width + 50; ctx.fillStyle = 'rgba(10,12,24,0.88)'; ctx.strokeStyle = cor; ctx.lineWidth = 4; ctx.beginPath(); ctx.roundRect(para[0] - w / 2, para[1] - 40, w, 80, 40); ctx.fill(); ctx.stroke(); ctx.restore(); api.texto(txt, para[0], para[1] + 2, 46, { cor }); }); }
  // Davi dormindo na areia (desenhado deitado no ponto da arena)
  function daviDeitado(ctx, cam, o = {}) {
    const [X, Z] = o.pos || ARENA_D, q = cam.p(X, 0, Z), a = 1.76 * q.s; if (q.dz < 0.6) return;
    ctx.save(); ctx.translate(q.x, q.y); ctx.scale(1, 0.92); ctx.rotate(o.rot === undefined ? -Math.PI / 2 : o.rot);
    window.desenharItem(ctx, { ...DAVIA, pose: { braco_d: 10, braco_e: -10, cabeca: 6 }, expressao: o.expressao || expr('neutro', { palpebra: 1 }) }, 0.1 * a, a / 2, a); ctx.restore();
    return { x: q.x, y: q.y, a };
  }
  // o Davi deitado como figura da cena (fica atrás/na frente dos outros conforme a distância)
  const deitado = (ctx, cam, pos, cb) => ({ f: () => { const p = daviDeitado(ctx, cam, { pos }); if (cb) cb(p); return p; }, pos, alt: 1.0, cor: QUENTE });
  // alguém voando para trás depois de um golpe (rotação no ar)
  function voando(ctx, cam, item, X, Y, Z, alt, rot) { const q = cam.p(X, Y, Z); if (q.dz < 0.6) return; const a = alt * q.s; ctx.save(); ctx.translate(q.x, q.y); ctx.rotate(rot); window.desenharItem(ctx, item, 0, a / 2, a); ctx.restore(); }
  // número de dano subindo
  function dano(ctx, api, x, y, txt, a, b, cor = '#FF5A4A', tam = 84) { const k = api.fase(a, a + 0.25, 'volta') * (1 - api.fase(b - 0.2, b)); if (k > 0) zoomEm(ctx, x, y - 60 * api.fase(a, b), k, () => api.texto(txt, x, y - 60 * api.fase(a, b), tam, { cor })); }
  // barra de vida da fera (no alto)
  function vidaFera(ctx, api, vida, antes, k = 1) { if (k <= 0) return; Combate.hud(ctx, 40, 150, 'TÉO · FERA', 14, vida, antes, { max: 900, w: 300, corRetrato: '#8A5A2A', t: api.t, alfa: k }); }
  // jogador do público: correndo pela areia na direção do alvo
  const PUBJ = (v, pose = 'parado', ex = 'raiva') => ({ ...PUB(v), pose, expressao: ex });
  const LIDER7 = (o = {}) => ({ ...LIDER5, opcoes: { ...LIDER5.opcoes, semCorrente: true, ...o } });
  const POSE_AGACHA = { coxa_d: -40, canela_d: 80, pe_d: -40, coxa_e: 40, canela_e: -80, pe_e: 40, braco_d: 40, antebraco_d: -20, braco_e: -60, antebraco_e: 10, tronco: 10, cabeca: -4, _desloca: [0, 0.9] };
  const LAMINA_K = 3.2;  // comprimento da Lâmina Rubra em unidades da cabeça (para a energia seguir a lâmina)
  const LUZ_TELAO = { x: 0, y: 6, z: 22, cor: '#FFD27A', forca: 1.4, raio: 10 };
  // painel holográfico (telão) flutuando sobre a arena
  function telao(ctx, api, x, y, s, k, linhas) {
    if (k <= 0) return; zoomEm(ctx, x, y, k, () => {
      const w = 900 * s, h = 380 * s; ctx.save(); const g = ctx.createLinearGradient(0, y - h / 2, 0, y + h / 2); g.addColorStop(0, 'rgba(60,36,6,0.92)'); g.addColorStop(1, 'rgba(26,14,4,0.92)');
      ctx.shadowColor = 'rgba(255,200,80,0.8)'; ctx.shadowBlur = 50; ctx.fillStyle = g; ctx.strokeStyle = '#FFD27A'; ctx.lineWidth = 7; ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, 30); ctx.fill(); ctx.stroke(); ctx.restore();
      for (let i = 0; i < 8; i++) { const a = api.t * 0.6 + i * 0.8; ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.fillStyle = 'rgba(255,220,140,0.05)'; ctx.fillRect(x - w / 2 + ((Math.sin(a) + 1) / 2) * w * 0.9, y - h / 2, 30 * s, h); ctx.restore(); }
      linhas.forEach(([txt, tam, cor], i) => api.texto(txt, x, y - h / 2 + (90 + i * 130) * s, tam * s, { cor }));
    });
  }
  // pernas firmes da fera (as pernas do 'parado', retas e no chão) — evita o joelho torto das poses agachadas
  const firme = (r, abre = 1) => { const P = window.TEO_LOBISOMEM_POSES.parado.angulos, d = r.pose._desloca || [0, 0];
    r.pose = { ...r.pose, coxa_d: P.coxa_d * abre, canela_d: P.canela_d * abre, pe_d: P.pe_d, coxa_e: P.coxa_e * abre, canela_e: P.canela_e * abre, pe_e: P.pe_e, _desloca: [d[0], 0.05] }; return r; };
  // atacantes em volta da fera: andam em círculo; os da lista 'golpes' correm até ela, armam o braço e batem no tempo certo
  // golpes: [{ i (índice em ang), t (segundo do impacto) }] → devolve [{ t, X, Z }] para desenhar o impacto
  function atacantes(api, cam, ents, u, o) {
    const C = o.centro || FERA_P, R0 = o.R0 || 2.9, out = [];
    o.ang.forEach((a0, i) => {
      const g = (o.golpes || []).find((h) => h.i === i); let R = R0 - (o.aperta || 0), anda = true, pose = null;
      const a = a0 + 0.1 * Math.sin(api.t * 0.6 + i * 1.7);
      if (g) { const vai = cl((u - (g.t - 0.5)) / 0.5), volta = cl((u - (g.t + 0.2)) / 0.5);
        R = mix(mix(R, 1.35, vai * vai), R, volta);
        if (vai > 0.35 && volta < 0.5) { anda = false; pose = u < g.t ? { braco_d: mix(40, 165, cl((vai - 0.35) / 0.5)), antebraco_d: -20, braco_e: -40, antebraco_e: 60, tronco: -4 } : { braco_d: -55, antebraco_d: -10, braco_e: -50, antebraco_e: 40, tronco: 14, cabeca: 6 }; } }
      const X = C[0] + Math.sin(a) * R, Z = C[1] + Math.cos(a) * R; if (Z < (o.zMin || 10)) return;
      ents.push({ f: () => api.personagem3d(cam, PUBJ(i % 8, pose || 'parado', 'raiva'), X, Z, 1.72, { olhaPara: C, luz: LUZ_FOGO, ...(anda ? { caminhar: api.t * 1.7 + i, velocidade: 1.8 } : {}) }), cor: QUENTE });
      if (g) out.push({ t: g.t, X, Z });
    });
    return out;
  }
  // o quanto a fera está "sentindo" um golpe agora (0..1), dados os segundos dos impactos
  const sentir = (u, ts) => Math.max(0, ...ts.map((t) => { const k = u - t; return k > -0.03 && k < 0.4 ? (k < 0.05 ? 1 : 1 - (k - 0.05) / 0.35) : 0; }));
  // a fera "acusa" o golpe: cabeça e tronco jogados para trás
  const acusa = (r, s) => { if (s > 0) r.pose = { ...r.pose, cabeca: (r.pose.cabeca || 0) - 18 * s, tronco: (r.pose.tronco || 0) - 9 * s, braco_d: (r.pose.braco_d || 0) + 14 * s, braco_e: (r.pose.braco_e || 0) - 14 * s }; if (s > 0.5) r.expressao = 'rugido'; return r; };
  // desenha o impacto de cada golpe no corpo da fera (faísca + número)
  function golpesNaFera(ctx, api, cam, u, hits, rf, txt = '-40') {
    for (const h of hits) { const k = u - h.t;
      if (!rf || !rf.pontoMundo || k < 0 || k > 0.9) continue; const tp = rf.pontoMundo('tronco', [0, 0.35]), qa = cam.p(h.X, 1.4, h.Z), x = mix(tp.x, qa.x, 0.35), y = mix(tp.y, qa.y, 0.3);
      if (k < 0.3) FeraFx.impacto(ctx, x, y, 1 - k / 0.3, 320); dano(ctx, api, x, y - 120, txt, h.t, h.t + 0.9, '#FF8A7A', 70); }
  }
  // relógio da mãe no canto (começa em 05:00 quando o Davi conecta e desce de verdade)
  const INI_RELOGIO = { conectado: 0, demora: 2.8, tcinco: 4.6, venceu: 7.0, pula: 12.0, adaga: 16.2 };
  function relogioMae(ctx, api, plano, u, k = 1) {
    if (k <= 0) return; const s = 300 - (INI_RELOGIO[plano] + u);
    ctx.save(); ctx.globalAlpha = k; ctx.font = '900 30px Inter'; ctx.fillStyle = '#FFB0A8'; ctx.textAlign = 'center'; ctx.fillText('TEMPO DA MÃE', 900, 82); ctx.restore();
    cronometro(ctx, api, 900, 140, s, k, 50);
  }
  // fundo desfocado da arena (para closes)
  const fosFundo =(ctx, api, cam, o = {}) => fos(ctx, api, cam, [], { desfoque: o.desfoque || 10, forca: 0, cena: { publico: o.publico === undefined ? 0.6 : o.publico, ...(o.cena || {}) } });

  // ============================ PARTE 8 · "Adaga Eclipse" ============================
  const DUR8 = [['capa', 4.6], ['lembranca', 3.0], ['sabe', 4.0], ['eclipse', 3.8], ['cade', 2.4], ['aqui', 2.4], ['olho', 4.4], ['espelho', 5.0], ['brilho', 2.6], ['vendo', 2.6], ['esquerda', 2.0], ['atras', 2.1], ['naove', 3.3], ['preciso', 2.2], ['montagem', 4.2], ['agora', 3.4], ['luz', 3.0], ['chao', 2.6], ['passo', 3.0], ['zero', 3.4], ['mae', 3.0], ['parte', 2.8]];
  const INI8 = {}; { let c = 0; for (const [id, d] of DUR8) { INI8[id] = c; c += d; } }
  // tempo que sobra no relógio da mãe: desce de verdade, menos na montagem (a luta de quase 4 minutos passa voando)
  function segMae(id, u) {
    const iM = INI8.montagem, iA = INI8.agora, t = INI8[id] + u, s0 = 280 - iM;
    if (t < iM) return 280 - t;
    if (t < iA) { const k = cl((t - iM) / (iA - iM)); return mix(s0, 15, k * k * (3 - 2 * k)); }
    return Math.max(0, 15 - (t - iA));
  }
  function relogio8(ctx, api, id, u, k = 1) {
    if (k <= 0) return; const s = segMae(id, u), pisca = s < 10 ? (Math.sin(api.t * 12) > 0 ? 1 : 0.55) : 1;
    ctx.save(); ctx.globalAlpha = k; ctx.font = '900 30px Inter'; ctx.fillStyle = '#FFB0A8'; ctx.textAlign = 'center'; ctx.fillText('TEMPO DA MÃE', 900, 82); ctx.restore();
    cronometro(ctx, api, 900, 140, s, k * pisca, 50);
  }
  const DV = [0.1, 11.6], LD = [0.7, 13.3], FR = [-1.5, 12.9];     // Davi, líder e fera na luta no escuro
  const LIDER8 = (pose, ex, o = {}) => ({ ...LIDER7({ semAdaga: true }), pose, expressao: ex, ...(o.fala ? { voz: 'lider' } : {}), semGesto: !!o.semGesto });
  const DAVI8 = (pose, ex, o = {}) => ({ ...DAVIE, pose, expressao: ex, ...(o.fala ? { voz: 'davi' } : {}) });
  const ESCURO = { escuro: 1, apagadas: 1, publico: 0.2 };
  const LUZ_ROXA = { lado: -1, forca: 0.8, cor: 'rgb(190,140,255)', sombra: 1 }, LUZ_RUBRA8 = { lado: 1, forca: 0.7, cor: 'rgb(255,120,100)', sombra: 1 };
  const SOMBRA = 'rgba(6,4,14,0.55)';                              // tom de silhueta para quem está no escuro
  // PUNHO FECHADO segurando a arma: desenhado POR CIMA do cabo, alinhado com ele (o cabo some dentro da mão,
  // só a guarda e o pomo aparecem). (x, y) = meio do cabo na tela; esc = px por unidade da mão; ang = ângulo da arma.
  // o: { escuro (0..1, mão no escuro), lado (1/-1: lado do polegar), borda }
  function punhoArma(ctx, x, y, esc, ang, tom, o = {}) {
    const esc2 = (c, k) => { if (!k) return c; const n = parseInt(c.slice(1), 16), f = (v) => Math.round(v * (1 - 0.72 * k) + 40 * 0.72 * k * (v === (n & 255) ? 1.4 : 0.6)); return `rgb(${f(n >> 16)},${f((n >> 8) & 255)},${f(n & 255)})`; };
    const base = esc2(tom.base, o.escuro), sombra = esc2(tom.sombra, o.escuro), luz = esc2(tom.luz || tom.base, o.escuro), L = o.lado || 1;
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(esc * L, esc); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    const lw = 0.024, borda = o.borda || 'rgba(22,14,30,0.92)';
    const corpo = new Path2D(); corpo.roundRect(-0.15, -0.15, 0.3, 0.31, 0.11);
    ctx.fillStyle = base; ctx.fill(corpo);
    ctx.save(); ctx.clip(corpo); const g = ctx.createLinearGradient(-0.15, 0, 0.15, 0); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, sombra); ctx.fillStyle = g; ctx.globalAlpha = 0.85; ctx.fillRect(-0.15, -0.16, 0.31, 0.34); ctx.globalAlpha = 1;
    ctx.fillStyle = luz; ctx.globalAlpha = 0.35; ctx.beginPath(); ctx.ellipse(-0.06, -0.02, 0.05, 0.11, 0, 0, TAU); ctx.fill(); ctx.restore();
    ctx.strokeStyle = borda; ctx.lineWidth = lw; ctx.stroke(corpo);
    // dedos enrolados no cabo (4 gomos) e os nós dos dedos na borda
    ctx.strokeStyle = 'rgba(22,14,30,0.55)'; ctx.lineWidth = lw * 0.7;
    for (const yy of [-0.075, 0.0, 0.075]) { ctx.beginPath(); ctx.moveTo(0.01, yy); ctx.quadraticCurveTo(0.09, yy + 0.012, 0.145, yy); ctx.stroke(); }
    // polegar por cima, perto da guarda
    const pol = new Path2D(); pol.roundRect(-0.16, -0.165, 0.2, 0.095, 0.047);
    ctx.fillStyle = base; ctx.fill(pol); ctx.save(); ctx.clip(pol); ctx.fillStyle = sombra; ctx.globalAlpha = 0.5; ctx.fillRect(-0.16, -0.1, 0.2, 0.04); ctx.restore();
    ctx.strokeStyle = borda; ctx.lineWidth = lw; ctx.stroke(pol);
    ctx.restore();
  }
  const PELE_LIDER = () => Estilo.tom('pele2'), LUVA_DAVI = () => Estilo.tom('azulArdosia');
  // adaga na mão do líder (desenhada por cima do corpo): devolve a ponta e o centro, para luz e golpe
  function adagaMao(ctx, api, rig, ang, o = {}) {
    if (!rig || !rig.pontoMundo) return null; const m = rig.pontoMundo('mao_d', [0, 0.1]), s = rig.escalaPx * (o.tam || 2.1);
    Valdor.adagaEpica(ctx, m.x, m.y, s, api.t, ang, { pega: true, brilho: o.brilho === undefined ? 1 : o.brilho, halo: o.halo === undefined ? 0.6 : o.halo });
    punhoArma(ctx, m.x, m.y, rig.escalaPx, ang, PELE_LIDER(), { escuro: o.escuro ? 0.75 : 0 });
    return { mao: [m.x, m.y], ponta: [m.x + Math.sin(ang) * s * 0.75, m.y - Math.cos(ang) * s * 0.75], meio: [m.x + Math.sin(ang) * s * 0.4, m.y - Math.cos(ang) * s * 0.4], s };
  }
  // Lâmina Rubra do Davi: ponto da mão e da ponta (a lâmina em si é desenhada pelo rig, via window.ESPADA_MAO)
  function laminaDavi(rig, ang) { if (!rig || !rig.pontoMundo) return null; const m = rig.pontoMundo('mao_d', [0, 0.1]), L = rig.escalaPx * LAMINA_K; return { mao: [m.x, m.y], ponta: [m.x + Math.sin(ang) * L, m.y - Math.cos(ang) * L], meio: [m.x + Math.sin(ang) * L * 0.55, m.y - Math.cos(ang) * L * 0.55], L }; }
  // brilho da lâmina por cima do escuro (para continuar acesa)
  function brilhoLamina(ctx, api, lam, k = 1) { if (!lam || k <= 0) return; MagiaFx.lamina(ctx, [mix(lam.mao[0], lam.ponta[0], 0.3), mix(lam.mao[1], lam.ponta[1], 0.3)], lam.ponta, api.t, '255,70,50', 0.7 * k); }
  // olhos acesos da fera (lobisomem de frente: olhos em [±0,28; −0,8] da cabeça)
  function olhosFera(ctx, rig, r, k, t) { if (!rig || !rig.pontoMundo || k <= 0) return null; const pts = [-0.28, 0.28].map((x) => { const p = rig.pontoMundo('cabeca', [x, -0.8]); return [p.x, p.y]; }); Noite.olhos(ctx, pts, r, k, t); return pts; }
  // rastro colorido (pontos em tela, o mais novo no fim): faixa que afina e some
  function rastroCor(ctx, pts, rgb, larg = 40) { if (!pts || pts.length < 2) return; ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.lineCap = 'round'; for (let i = 1; i < pts.length; i++) { const f = i / (pts.length - 1); ctx.strokeStyle = `rgba(${rgb},${0.8 * f})`; ctx.lineWidth = larg * f; ctx.beginPath(); ctx.moveTo(...pts[i - 1]); ctx.lineTo(...pts[i]); ctx.stroke(); ctx.strokeStyle = `rgba(255,255,255,${0.7 * f})`; ctx.lineWidth = larg * f * 0.3; ctx.stroke(); } ctx.restore(); }
  // choque de lâminas: faíscas + estrela + clarão curto
  function choque(ctx, x, y, k, rgb = '255,220,150') { if (k < 0 || k > 1) return; MagiaFx.faiscas(ctx, x, y, 260 * (0.6 + k), k * 3, rgb, 1 - k, { n: 26, abre: 6.28, sobe: 0, ciclo: 1 }); if (k < 0.35) { ctx.save(); RefFx.estrela(ctx, x, y, 170 * (1 - k / 0.35), 6, k * 3, 'rgba(255,250,235,0.95)'); ctx.restore(); } Valdor.brilhoRadial(ctx, x, y, 380 * (1 - k * 0.5), rgb, 0.9 * (1 - k)); }
  // posição da adaga voando (3D): k 0 → 1 do arranque até cravar na areia
  const ADAGA_DE = [0.75, 1.35, 13.1], ADAGA_ATE = [-0.2, 0.08, 12.4];
  const voo = (k) => [mix(ADAGA_DE[0], ADAGA_ATE[0], k), mix(ADAGA_DE[1], ADAGA_ATE[1], k) + 2.6 * Math.sin(Math.PI * k), mix(ADAGA_DE[2], ADAGA_ATE[2], k)];
  function adagaVoando(ctx, api, cam, k, o = {}) {
    if (k <= 0) return null; const kk = Math.min(1, k), P = voo(kk), q = cam.p(P[0], P[1], P[2]); if (q.dz < 0.5) return null;
    const s = 0.55 * q.s, giro = kk < 1 ? kk * 15 : 2.6;
    if (kk < 1) { const pts = []; for (let j = 12; j >= 0; j--) { const kj = Math.max(0, kk - j * 0.018), Pj = voo(kj), qj = cam.p(Pj[0], Pj[1], Pj[2]); pts.push([qj.x, qj.y]); } rastroCor(ctx, pts, '170,110,255', s * 0.35); }
    Valdor.adagaEpica(ctx, q.x, q.y, s, api.t, giro, { brilho: 1.2, halo: o.halo === undefined ? 0.8 : o.halo });
    return { x: q.x, y: q.y, s };
  }
  // posições das chamas da arena em tela (as 12 dos braseiros; i = ordem em que apagam)
  function chamasTela(cam) { const L = []; for (let i = 0; i < 12; i++) { const ang = (i / 12) * TAU + 0.26; if (Math.abs(Math.atan2(Math.sin(ang + Math.PI / 2), Math.cos(ang + Math.PI / 2))) < 0.3) continue; const x = Math.cos(ang) * 8.3, z = 14 + Math.sin(ang) * 8.3, q = cam.p(x, 2.75, z); if (q.dz > 0.5) L.push({ i, x: q.x, y: q.y, s: q.s }); } return L; }
  // fumaça das chamas que apagaram (apagadas 0..1, a mesma ordem do cenário)
  function fumacaChamas(ctx, cam, apagadas, t) { for (const c of chamasTela(cam)) { const k = apagadas * 14 - c.i; if (k > 0 && k < 4) RefFx.fumacinha(ctx, c.x, c.y, 0.35 * c.s, k / 4, c.i); } }
  // mão da mãe (2D) chegando no capacete
  // olho humano no cartão creme: pupila abrindo (0..1)
  function olhoHumano(ctx, cx, cy, R, pupila) {
    ctx.save(); ctx.lineJoin = 'round'; ctx.lineWidth = 10; ctx.strokeStyle = '#2A3A3A';
    ctx.beginPath(); ctx.moveTo(cx - R * 1.7, cy); ctx.quadraticCurveTo(cx, cy - R * 1.35, cx + R * 1.7, cy); ctx.quadraticCurveTo(cx, cy + R * 1.35, cx - R * 1.7, cy); ctx.closePath(); ctx.fillStyle = '#FFFFFF'; ctx.fill(); ctx.save(); ctx.clip();
    const g = ctx.createRadialGradient(cx, cy, R * 0.1, cx, cy, R * 0.82); g.addColorStop(0, '#8A5A30'); g.addColorStop(1, '#4A2C14'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(cx, cy, R * 0.82, 0, TAU); ctx.fill();
    ctx.strokeStyle = 'rgba(255,220,170,0.4)'; ctx.lineWidth = 3; for (let i = 0; i < 30; i++) { const a = (i / 30) * TAU; ctx.beginPath(); ctx.moveTo(cx + Math.cos(a) * R * 0.32, cy + Math.sin(a) * R * 0.32); ctx.lineTo(cx + Math.cos(a) * R * 0.78, cy + Math.sin(a) * R * 0.78); ctx.stroke(); }
    ctx.fillStyle = '#0A0608'; ctx.beginPath(); ctx.arc(cx, cy, R * (0.18 + 0.5 * pupila), 0, TAU); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,0.9)'; ctx.beginPath(); ctx.ellipse(cx - R * 0.28, cy - R * 0.3, R * 0.12, R * 0.07, -0.5, 0, TAU); ctx.fill(); ctx.restore();
    ctx.lineWidth = 10; ctx.strokeStyle = '#2A3A3A'; ctx.beginPath(); ctx.moveTo(cx - R * 1.7, cy); ctx.quadraticCurveTo(cx, cy - R * 1.35, cx + R * 1.7, cy); ctx.quadraticCurveTo(cx, cy + R * 1.35, cx - R * 1.7, cy); ctx.closePath(); ctx.stroke();
    if (pupila > 0.08) { ctx.fillStyle = '#D9572A'; ctx.strokeStyle = '#D9572A'; ctx.lineWidth = 8; for (const sd of [-1, 1]) { const x0 = cx + sd * R * (0.24 + 0.5 * pupila), x1 = x0 + sd * 80; ctx.beginPath(); ctx.moveTo(x0 + sd * 8, cy); ctx.lineTo(x1, cy); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x1 + sd * 22, cy); ctx.lineTo(x1, cy - 16); ctx.lineTo(x1, cy + 16); ctx.closePath(); ctx.fill(); } }
    ctx.restore();
  }
  // relógio de ponteiro enchendo (minutos no escuro)
  function relogioMin(ctx, api, cx, cy, R, min) {
    ctx.save(); ctx.fillStyle = '#FFFFFF'; ctx.strokeStyle = '#2A3A3A'; ctx.lineWidth = 10; ctx.beginPath(); ctx.arc(cx, cy, R, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.fillStyle = 'rgba(30,110,106,0.35)'; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, R - 12, -Math.PI / 2, -Math.PI / 2 + (min / 60) * TAU); ctx.closePath(); ctx.fill();
    for (let i = 0; i < 12; i++) { const a = (i / 12) * TAU; ctx.lineWidth = i % 3 ? 4 : 8; ctx.beginPath(); ctx.moveTo(cx + Math.cos(a) * R * 0.8, cy + Math.sin(a) * R * 0.8); ctx.lineTo(cx + Math.cos(a) * R * 0.92, cy + Math.sin(a) * R * 0.92); ctx.stroke(); }
    const a = -Math.PI / 2 + (min / 60) * TAU; ctx.strokeStyle = '#D9572A'; ctx.lineWidth = 12; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + Math.cos(a) * R * 0.72, cy + Math.sin(a) * R * 0.72); ctx.stroke();
    ctx.fillStyle = '#2A3A3A'; ctx.beginPath(); ctx.arc(cx, cy, 14, 0, TAU); ctx.fill(); ctx.restore();
    api.texto(Math.round(min) + ' MIN', cx, cy + R + 70, 70, { cor: '#D9572A' });
  }
  // olho do lobo em corte no cartão creme: a luz entra, bate no espelho do fundo e volta (passa duas vezes pela retina)
  function olhoLobo(ctx, api, cx, cy, R, k, t) {
    ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.fillStyle = '#FFFFFF'; ctx.strokeStyle = '#2A3A3A'; ctx.lineWidth = 10; ctx.beginPath(); ctx.arc(cx, cy, R, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#E8F4F2'; ctx.beginPath(); ctx.arc(cx - R * 0.98, cy, R * 0.42, -1.15, 1.15); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#BFE3DE'; ctx.beginPath(); ctx.ellipse(cx - R * 0.62, cy, R * 0.15, R * 0.32, 0, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = '#E86A80'; ctx.lineWidth = 14; ctx.beginPath(); ctx.arc(cx, cy, R * 0.88, -0.95, 0.95); ctx.stroke();
    const g = ctx.createLinearGradient(cx + R * 0.7, cy - R, cx + R, cy + R); g.addColorStop(0, '#FFD24A'); g.addColorStop(0.5, '#3FD6B0'); g.addColorStop(1, '#FFC23A');
    ctx.strokeStyle = g; ctx.lineWidth = 22; ctx.beginPath(); ctx.arc(cx, cy, R * 0.96, -0.72, 0.72); ctx.stroke();
    const ida = cl(k * 2), volta = cl(k * 2 - 1), A = [cx - R * 2.0, cy - R * 0.32], B = [cx + R * 0.93, cy + R * 0.05], C = [cx - R * 2.0, cy + R * 0.42];
    ctx.lineWidth = 16; ctx.strokeStyle = '#F2B01E'; ctx.shadowColor = 'rgba(255,190,40,0.8)'; ctx.shadowBlur = 18;
    if (ida > 0) { ctx.beginPath(); ctx.moveTo(...A); ctx.lineTo(mix(A[0], B[0], ida), mix(A[1], B[1], ida)); ctx.stroke(); }
    if (volta > 0) { ctx.strokeStyle = '#FF9A1E'; ctx.beginPath(); ctx.moveTo(...B); ctx.lineTo(mix(B[0], C[0], volta), mix(B[1], C[1], volta)); ctx.stroke(); ctx.shadowBlur = 0; RefFx.estrela(ctx, B[0], B[1], 60 * (1 - 0.3 * Math.sin(t * 8)), 8, t, '#FFF4C0'); }
    ctx.restore();
    return { espelho: [cx + R * 0.98, cy - R * 0.5], retina: [cx + R * 0.7, cy + R * 0.75], luz: A };
  }
  // seta com rótulo em tinta (cartão creme)
  function rotuloTinta(ctx, api, de, para, txt, k, cor = '#2A3A3A', tam = 50) { if (k <= 0) return; ctx.save(); ctx.globalAlpha = cl(k * 2); ctx.strokeStyle = cor; ctx.lineWidth = 7; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(...de); ctx.lineTo(mix(de[0], para[0], cl(k)), mix(de[1], para[1], cl(k))); ctx.stroke(); ctx.restore(); zoomEm(ctx, para[0], para[1], cl(k), () => { ctx.save(); ctx.font = `900 ${tam}px Inter`; const w = ctx.measureText(txt).width + 50; ctx.fillStyle = cor; ctx.beginPath(); ctx.roundRect(para[0] - w / 2, para[1] - tam * 0.8, w, tam * 1.6, tam * 0.8); ctx.fill(); ctx.fillStyle = '#F6EEDB'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(txt, para[0], para[1] + 3); ctx.restore(); }); }
  // pose de golpe do líder (antecipação → corte → continuação)
  const LIDER_GOLPE = (k) => poseChave(k, [[0, { braco_d: 40, antebraco_d: -60, braco_e: -30, antebraco_e: 40 }], [0.45, { braco_d: 150, antebraco_d: -30, braco_e: -50, antebraco_e: 30, tronco: -6 }], [0.62, { braco_d: -40, antebraco_d: -10, braco_e: -40, antebraco_e: 40, tronco: 12, cabeca: 4 }, 'golpe'], [1, { braco_d: -20, antebraco_d: -30, braco_e: -30, antebraco_e: 40, tronco: 6 }]]);
  // fera "escura" (silhueta) com olhos acesos, posição e pose prontas
  const feraEntrada = (api, cam, r, X, Z, cb, o = {}) => ({ f: () => { const rf = api.personagem3d(cam, fera(r, o.item || {}), X, Z, 2.6, { luz: o.luz || LUZ_LUA, ...(o.op || {}) }); if (cb) cb(rf); return rf; }, cor: o.cor === undefined ? SOMBRA : o.cor });
  // lembrança (Parte 1): o campo de dia, o Kael com a Adaga Eclipse na cintura e o Davi iniciante olhando
  const FORTE = { fabrica: 'criarJogadorForte', registroPoses: 'POSES_PADRAO' };
  function sonhoDavi(ctx, api, o = {}) {
    const cam = api.orbita({ alvo: [0.2, 1.1, 4.6], raio: 4.0, ang: 0.6, altura: 1.4, f: 1150, ySalvo: 960, nevoa: Cenarios3D.valdor.nevoa });
    const C = api.camada(); Cenarios3D.valdor.desenhar(C.getContext('2d'), cam, { t: api.t }); api.desfocar(C, 14);
    const k = o.k === undefined ? 0.5 : o.k, olhar = mix(0.014, -0.004, k);
    close(api, { ...DAVIJ, pose: 'parado', expressao: expr(o.ex || 'espanto', { olhar: [olhar, -0.002] }) }, 540, 820, 380, { luz: LUZ_CAMPO });
    Valdor.brilhoRadial(ctx, mix(1000, 700, k), 860, 420, '155,92,255', 0.45);
  }
  function lembrancaCampo(ctx, api, o = {}) {
    const fx = mix(2.4, -0.8, cl((o.k === undefined ? api.u / (api.dur || 1) : o.k))), fz = 7.2;
    const cam = api.orbita({ alvo: [0.2, 1.1, 4.6], raio: o.raio || 4.0, ang: o.ang === undefined ? 0.15 : o.ang, altura: 1.4, f: o.f || 1150, ySalvo: o.ySalvo || 960, nevoa: Cenarios3D.valdor.nevoa });
    Cenarios3D.valdor.desenhar(ctx, cam, { t: api.t });
    let rigF = null;
    emOrdem(cam, [
      [fx, fz, () => { rigF = api.personagem3d(cam, { ...FORTE, pose: 'parado', expressao: 'serio' }, fx, fz, 1.9, { rumo: Math.PI / 2, caminhar: api.t * 0.9, velocidade: 0.8, luz: LUZ_CAMPO }); }],
      [-1.0, 3.6, () => api.personagem3d(cam, { ...DAVIJ, pose: 'parado', expressao: expr('feliz', { olhar: [0.012, -0.004] }) }, -1.0, 3.6, 1.76, { olhaPara: [fx, fz], luz: LUZ_CAMPO })],
    ]);
    if (rigF && rigF.escalaPx) { const c = rigF.pontoMundo('cabeca', [0, -1.25]); Valdor.placaNivel(ctx, c.x, c.y, 80, 1, { tam: 40, cor: AMARELO, nome: 'KAEL' }); const cin = rigF.pontoMundo('quadril', [0, 0.1]); Valdor.brilhoRadial(ctx, cin.x, cin.y, rigF.escalaPx * 0.9, '155,92,255', 0.6 + 0.2 * Math.sin(api.t * 6)); }
    Cenarios3D.valdor.frente(ctx, cam, { t: api.t, forca: 0.6 });
    return rigF;
  }

  window.PLANOS = {
    // 1) gancho: a Adaga Eclipse gigante na mão do líder → corte para a lembrança em sépia (o primeiro dia no jogo)
    capa(ctx, u, d, api) {
      if (u < 2.25) {
        const cam = camFos(api, { x: 0.4, y: 1.3, z: 13.2, yaw: 0, cy: 900, f: 1000, mov: false }); fosFundo(ctx, api, cam, { desfoque: 16, publico: 0.4 });
        const z = 1 + 0.08 * api.fase(0, 2.25);
        zoomEm(ctx, 540, 900, z, () => {
          const rl = close(api, LIDER8({ braco_d: 60, antebraco_d: -110, mao_d: -10, braco_e: -20, antebraco_e: 30, cabeca: 4 }, 'raiva', { semGesto: true }), 520, 640, 300, { luz: LUZ_ROXA });
          if (rl && rl.pontoMundo) { const m = rl.pontoMundo('mao_d', [0, 0.1]); MagiaFx.aura(ctx, m.x, m.y - 80, 560, api.t, '160,90,255', 1, { larg: 0.3, alt: 1.0 }); Valdor.adagaEpica(ctx, m.x, m.y, 640, api.t, Math.sin(api.t * 0.9) * 0.04, { pega: true, brilho: 0.8 + 0.3 * Math.sin(api.t * 6), halo: 1 }); punhoArma(ctx, m.x, m.y, rl.escalaPx, Math.sin(api.t * 0.9) * 0.04, PELE_LIDER()); MagiaFx.faiscas(ctx, m.x, m.y - 330, 260, api.t, '190,140,255', 1, { n: 18, ciclo: 1.4, abre: 6.28, sobe: 0 }); }
        });
        MagiaFx.particulas(ctx, 0, 300, W, 1400, api.t, '170,110,255', 0.8, 36);
        const k = api.fase(0.4, 0.8, 'volta'); api.rosto(540, 1500, 120); visor(ctx, 540, 1500, 900, 190, '#B07CFF', k);
        if (k > 0) zoomEm(ctx, 540, 1500, k, () => { api.texto('ADAGA ECLIPSE', 540, 1462, 66, { cor: '#D9C2FF' }); api.texto('ÉPICA · R$ 15.000', 540, 1540, 50, { cor: '#FFD27A' }); });
        MagiaFx.clarao(ctx, 1 - api.fase(0, 0.3), '170,110,255');
        return;
      }
      // lembrança: o Kael passa, o Davi iniciante segue a adaga com os olhos
      const k = (u - 2.25) / (d - 2.25);
      if (u < 3.45) lembrancaCampo(ctx, api, { k: 0.35 + 0.4 * k, ang: mix(0.2, 0.05, k) }); else sonhoDavi(ctx, api, { k: (u - 3.45) / (d - 3.45) });
      RefFx.sepia(ctx, 1, api.t); tag(ctx, 60, 70, 'O PRIMEIRO DIA', '#F2DDB0');
      flash(ctx, u - 2.25, 0.9);
    },
    // 2) tela dividida: em cima a lembrança (o sonho), embaixo hoje (a adaga apontada pra ele)
    lembranca(ctx, u, d, api) {
      dividir(ctx, api, () => {
        sonhoDavi(ctx, api, { k: 0.4 + 0.2 * u / d, ex: 'feliz' });
        RefFx.sepia(ctx, 1, api.t, { borda: false });
      }, () => {
        const cam = camFos(api, { x: 0.4, y: 1.3, z: 13.0, yaw: 0, cy: 900, f: 1000, mov: false }); fosFundo(ctx, api, cam, { desfoque: 14, publico: 0.3 });
        const ap = api.fase(0.2, 0.9);
        const rl = close(api, LIDER8({ braco_d: mix(20, 75, ap), antebraco_d: mix(-60, -20, ap), braco_e: -20, antebraco_e: 30, cabeca: 2 }, exprTempo(u, [[0, 'raiva'], [1.2, expr('rindo', { olhar: [0, 0.004] })]]), { semGesto: true }), 540, 760, 290, { luz: LUZ_ROXA });
        adagaMao(ctx, api, rl, mix(0.3, 0.8, ap), { tam: 2.3, halo: 0.8 });
        const z = 1 + 0.06 * api.fase(0, d); camFx(ctx, api, { zoom: z, cy: 960 });
      }, { oa: 380, ob: 420 });
      tag(ctx, 36, 40, 'O SONHO', '#F2DDB0'); tag(ctx, 36, 1000, 'AGORA', '#C9A8FF');
      relogio8(ctx, api, 'lembranca', u, 1);
    },
    // 3) o líder, convencido: "Sabe o que essa adaga faz, garoto?" (a expressão muda no meio da fala)
    sabe(ctx, u, d, api) {
      const cam = camFos(api, { x: 0.7, y: 1.55, z: 13.6, yaw: -0.04, cy: 900, f: 1350, mov: { orbita: 0.05, empurra: 0.1, sobe: 0, dist: 3.2 } });
      const sobe = api.fase(2.2, 3.0); let rl;
      const ents = [{ f: () => (rl = api.personagem3d(cam, LIDER8({ braco_d: mix(40, 130, sobe), antebraco_d: mix(-80, -30, sobe), braco_e: -25, antebraco_e: 35, cabeca: mix(2, -4, sobe) }, exprTempo(u, [[0, expr('rindo', { olhar: [0, 0.004] })], [1.9, 'raiva']]), { fala: true }), LD[0] - 0.3, 16.6, 1.82, { rumo: 0, luz: LUZ_FOGO })), cor: QUENTE }];
      fos(ctx, api, cam, ents, { folgaFoco: 1.2, cena: { publico: 0.8 }, depois: () => {
        const a = adagaMao(ctx, api, rl, mix(0.5, 0.05, sobe), { brilho: 0.8 + 0.6 * sobe, halo: sobe });
        if (a && sobe > 0) { MagiaFx.aura(ctx, a.mao[0], a.mao[1] - 40, 420, api.t, '160,90,255', sobe, { larg: 0.35, alt: 1.1 }); MagiaFx.faiscas(ctx, a.ponta[0], a.ponta[1], 180, api.t, '190,140,255', sobe, { n: 14, ciclo: 1.2, abre: 6.28, sobe: 0 }); }
        if (rl && rl.pontoMundo) { const c = rl.pontoMundo('cabeca', [0, -1.25]); placaNivel(ctx, c.x, c.y - 30, 'LÍDER · NV 41', '#FF5A4A', api.fase(0.1, 0.4, 'volta')); }
      } });
      relogio8(ctx, api, 'sabe', u);
    },
    // 4) o eclipse: um sol negro nasce da adaga e as chamas da arena apagam uma a uma
    eclipse(ctx, u, d, api) {
      const cam = camFos(api, { x: 0.2, y: 0.95, z: 8.6, yaw: 0, cy: 1150, f: 880, mov: { orbita: 0.03, empurra: 0.05, sobe: 0, dist: 6 } });
      const sol = api.fase(0.2, 1.4), apaga = api.fase(0.9, 2.8), esc = api.fase(1.0, 3.2); let rl, rd, rf;
      espada(api, -0.5, 1.0);
      const ents = [
        { f: () => (rl = api.personagem3d(cam, LIDER8({ braco_d: 165, antebraco_d: -8, braco_e: -30, antebraco_e: 40, cabeca: -8 }, 'raiva', { semGesto: true }), 0.6, 15.6, 1.82, { rumo: 0, luz: LUZ_FOGO })), cor: QUENTE },
        { f: () => (rd = api.personagem3d(cam, DAVI8({ braco_d: 30, antebraco_d: -50, braco_e: -40, antebraco_e: 30, cabeca: -10 }, 'espanto'), 0.9, 11.4, 1.76, { rumo: Math.PI - 0.2, luz: LUZ_FOGO })), cor: QUENTE },
        feraEntrada(api, cam, firme(MOV().respira(api.t, 'frente')), -0.9, 11.9, (r) => { rf = r; }, { cor: QUENTE, luz: LUZ_FOGO, op: { rumo: Math.PI - 0.3 } }),
      ];
      fos(ctx, api, cam, ents, { cena: { publico: 0.6, escuro: esc * 0.9, apagadas: apaga }, fim: () => {
        fumacaChamas(ctx, cam, apaga, api.t);
        const a = rl && rl.pontoMundo ? rl.pontoMundo('mao_d', [0, 0.1]) : { x: 540, y: 600 };
        const sx = mix(a.x, 540, sol), sy = mix(a.y - 60, 380, sol);
        RefFx.escuro(ctx, esc * 0.92, [{ x: sx, y: sy, r: 700, a: 0.75, cor: '160,100,255' }, { x: a.x, y: a.y, r: 260, a: 0.8, cor: '160,100,255' }, ...(rd ? [{ ...((l) => ({ x: l.meio[0], y: l.meio[1] }))(laminaDavi(rd, -0.5)), r: 300, a: 0.7, cor: '255,90,70' }] : [])]);
        if (sol > 0) { ctx.save(); ctx.globalCompositeOperation = 'screen'; MagiaFx.raios(ctx, sx, sy, 600, api.t, '170,110,255', 0.6 * sol * (1 - esc * 0.5)); ctx.restore(); RefFx.solNegro(ctx, sx, sy, mix(40, 170, sol), sol, api.t); }
        if (rl) adagaMao(ctx, api, rl, 0.1, { brilho: 1.3, halo: 1 });
        if (rd) brilhoLamina(ctx, api, laminaDavi(rd, -0.5), 0.8);
        olhosFera(ctx, rf, 26, esc, api.t);
      } });
      if (sol > 0 && sol < 1) api.tremor(4 * sol);
      relogio8(ctx, api, 'eclipse', u);
    },
    // 5) no escuro: o Davi só enxerga o que a Lâmina Rubra ilumina — "Cadê ele?!"
    cade(ctx, u, d, api) {
      const cam = camFos(api, { x: 0.3, y: 1.3, z: 12.6, yaw: 0, cy: 900, f: 1000, mov: false }); fosFundo(ctx, api, cam, { desfoque: 12, publico: 0, cena: ESCURO });
      const olha = Math.sin(u * 2.6) * 0.012, ang = -0.32 + 0.1 * Math.sin(u * 2.6);
      espada(api, ang, 1.4);
      const rd = close(api, DAVI8({ braco_d: 30, antebraco_d: -112, braco_e: -40, antebraco_e: 30, cabeca: -4 + 6 * Math.sin(u * 2.6) }, exprTempo(u, [[0, expr('medo', { olhar: [olha, 0] })], [1.0, expr('preocupado', { olhar: [-olha, 0] })]]), { fala: true }), 540, 820, 330, { luz: LUZ_RUBRA8 });
      const lam = laminaDavi(rd, ang), c = rd && rd.pontoMundo ? rd.pontoMundo('cabeca', [0, -0.4]) : { x: 540, y: 700 };
      RefFx.escuro(ctx, 1, [...(lam ? [{ x: lam.meio[0], y: lam.meio[1], r: 620, a: 0.95, cor: '255,80,60' }] : []), { x: c.x, y: c.y, r: 420, a: 0.72 }]);
      brilhoLamina(ctx, api, lam, 1); suor(ctx, rd, api.t, 0.8);
      api.tremor(1.5 + 1.5 * Math.sin(api.t * 9));
      relogio8(ctx, api, 'cade', u);
    },
    // 6) um sussurro atrás dele — "Aqui." — e o corte roxo: quadro de impacto, −90
    aqui(ctx, u, d, api) {
      const cam = camFos(api, { x: 0.3, y: 1.3, z: 12.6, yaw: 0, cy: 900, f: 1000, mov: false }); fosFundo(ctx, api, cam, { desfoque: 12, publico: 0, cena: ESCURO });
      const T = 1.05, golpe = cl((u - 0.55) / 0.8), leva = api.fase(T, T + 0.15) * (1 - api.fase(T + 0.6, T + 1.2));
      espada(api, -0.32, 1.2);
      // o líder atrás, à esquerda (mais longe = menor), só o brilho da adaga mostra o rosto
      const rl = close(api, LIDER8(u < 0.55 ? { braco_d: 40, antebraco_d: -70, braco_e: -20, antebraco_e: 30, cabeca: 6 } : LIDER_GOLPE(golpe), exprTempo(u, [[0, expr('rindo', { olhar: [0.01, 0] })], [0.6, 'raiva']]), { fala: true, semGesto: true }), mix(300, 420, api.fase(0.5, T)), 640, 230, { luz: LUZ_ROXA });
      const rd = close(api, DAVI8({ braco_d: 30 + 25 * leva, antebraco_d: -112 + 30 * leva, braco_e: -40 - 30 * leva, antebraco_e: 30, tronco: 10 * leva, cabeca: -4 + 12 * leva, _desloca: [0.15 * leva, 0] }, u < T ? expr('medo', { olhar: [-0.012, 0] }) : 'medo'), 700, 900, 320, { luz: LUZ_RUBRA8 });
      const lam = laminaDavi(rd, -0.32), angA = u < 0.55 ? 0.25 : mix(-0.2, 2.6, cl((golpe - 0.4) / 0.25)), a = rl && rl.pontoMundo ? rl.pontoMundo('mao_d', [0, 0.1]) : null;
      RefFx.escuro(ctx, 1, [...(a ? [{ x: a.x, y: a.y - 80, r: 330, a: 0.85, cor: '160,100,255' }] : []), ...(lam ? [{ x: lam.meio[0], y: lam.meio[1], r: 520, a: 0.9, cor: '255,80,60' }] : [])]);
      brilhoLamina(ctx, api, lam, 1); const ad = adagaMao(ctx, api, rl, angA, { tam: 2.2, halo: 0.5, escuro: true });
      // rastro roxo do corte
      const H = window.__h8a || (window.__h8a = { p: [] }); if (ad && golpe > 0.4 && golpe < 0.75) { H.p.push(ad.ponta); if (H.p.length > 8) H.p.shift(); rastroCor(ctx, H.p, '170,110,255', 70); } else if (golpe <= 0.4 || golpe >= 0.85) H.p = [];
      const c = rd && rd.pontoMundo ? rd.pontoMundo('tronco', [0, 0.4]) : { x: 700, y: 1100 };
      RefFx.impacto(ctx, c.x, c.y, (u - T) / 0.3, { r: 240, tinta: '200,120,255' });
      if (u > T && u < T + 0.4) api.tremor(14 * (1 - (u - T) / 0.4));
      dano(ctx, api, c.x + 60, c.y - 300, '-90', T + 0.05, T + 1.2, '#D9A0FF', 110);
      const vida = mix(0.82, 0.41, api.fase(T, T + 0.2)); hudDavi(ctx, api, vida, 0, undefined, { aVida: api.fase(T, T + 0.15), vidaAntes: mix(0.82, vida, api.fase(T + 0.4, T + 1.0)) });
      relogio8(ctx, api, 'aqui', u);
    },
    // 7) ciência (cartão da referência): no escuro a pupila abre, mas o olho humano leva ~30 min para se acostumar
    olho(ctx, u, d, api) {
      const A = RefFx.cartao(ctx, api.fase(0, 0.4), 'NO ESCURO');
      const pup = api.fase(0.4, 4.2);
      olhoHumano(ctx, 540, A.y + 400, 250, pup);
      rotuloTinta(ctx, api, [540, A.y + 600], [540, A.y + 720], 'A PUPILA ABRE', api.fase(0.6, 1.0), '#2A3A3A', 46);
      relogioMin(ctx, api, 540, A.y + 930, 175, 30 * api.fase(1.8, 3.6));
    },
    // 8) ciência: o olho do lobo tem um espelho no fundo (tapetum lucidum) — a luz passa duas vezes
    espelho(ctx, u, d, api) {
      const A = RefFx.cartao(ctx, api.fase(0, 0.4), 'OLHO DO LOBO');
      const k = api.fase(1.0, 3.6), R = olhoLobo(ctx, api, 600, A.y + 600, 330, k, api.t);
      rotuloTinta(ctx, api, R.espelho, [800, A.y + 170], 'ESPELHO', api.fase(0.7, 1.1), '#1E6E6A', 50);
      rotuloTinta(ctx, api, R.luz, [210, A.y + 330], 'LUZ', api.fase(1.0, 1.3), '#D9572A', 46);
      const k2 = api.fase(3.0, 3.4, 'volta'); if (k2 > 0) zoomEm(ctx, 540, A.y + 1020, k2, () => { ctx.save(); ctx.fillStyle = '#D9572A'; ctx.beginPath(); ctx.roundRect(240, A.y + 940, 600, 160, 80); ctx.fill(); ctx.restore(); api.texto('LUZ 2X', 540, A.y + 1022, 96, { cor: '#FFF4E0' }); });
    },
    // 9) por isso ele brilha no escuro: a fera vira silhueta e só os olhos acendem
    brilho(ctx, u, d, api) {
      const cam = camFos(api, { x: 0.9, y: 2.0, z: 9.8, yaw: 0, cy: 860, f: mix(1150, 1500, api.fase(0, d)), mov: false });
      const r = firme(MOV().respira(api.t, 'frente')); let rf;
      fos(ctx, api, cam, [feraEntrada(api, cam, r, 0.9, 12.5, (x) => { rf = x; }, { cor: 'rgba(10,8,26,0.72)' })], { cena: ESCURO, fim: () => {
        const ce = rf && rf.pontoMundo ? rf.pontoMundo('cabeca', [0, -0.6]) : { x: 540, y: 700 }; RefFx.escuro(ctx, 1, [{ x: ce.x, y: ce.y + 200, r: 700, a: 0.45 }], { max: 0.8 });
        const ac = api.fase(0.4, 0.7); if (rf) { const p = olhosFera(ctx, rf, 40 * (1 + 0.6 * (1 - ac)), ac, api.t); if (p && ac > 0.2) for (const q of p) { ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.strokeStyle = `rgba(255,220,120,${0.6 * ac})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(q[0] - 220 * ac, q[1]); ctx.lineTo(q[0] + 220 * ac, q[1]); ctx.stroke(); ctx.restore(); } }
      } });
      relogio8(ctx, api, 'brilho', u);
    },
    // 10) "Eu tô vendo ele.": os olhos da fera → a visão da fera (tudo em âmbar): o líder rondando o Davi
    vendo(ctx, u, d, api) {
      if (u < 1.0) {
        const cam = camFos(api, { x: 0.9, y: 2.1, z: 10.8, yaw: 0, cy: 880, f: 1500, mov: false });
        const r = firme(MOV().respira(api.t, 'frente')); let rf;
        fos(ctx, api, cam, [feraEntrada(api, cam, r, 0.9, 12.5, (x) => { rf = x; }, { cor: 'rgba(10,8,26,0.7)', item: { voz: 'teo' } })], { cena: ESCURO, fim: () => { const ce = rf && rf.pontoMundo ? rf.pontoMundo('cabeca', [0, -0.6]) : { x: 540, y: 700 }; RefFx.escuro(ctx, 1, [{ x: ce.x, y: ce.y + 150, r: 650, a: 0.45 }], { max: 0.82 }); olhosFera(ctx, rf, 46, 1, api.t); } });
        relogio8(ctx, api, 'vendo', u);
        return;
      }
      const cam = camFos(api, { x: -1.2, y: 2.3, z: 8.2, yaw: 0.12, cy: 900, f: 1050, mov: { orbita: 0.03, empurra: 0.05, sobe: 0, dist: 4 } });
      espada(api, -0.4 + 0.2 * Math.sin(api.t * 2), 1.0);
      const ka = (u - 1.0) / 1.6, LX = mix(-2.6, -1.0, ka), LZ = mix(13.6, 12.6, ka); let rl;
      fos(ctx, api, cam, [
        { f: () => api.personagem3d(cam, DAVI8({ braco_d: 30, antebraco_d: -60, braco_e: -40, antebraco_e: 30 }, expr('medo', { olhar: [0.01 * Math.sin(api.t * 2), 0] })), DV[0], DV[1], 1.76, { rumo: 0.2, luz: LUZ_FOGO }) },
        { f: () => (rl = api.personagem3d(cam, LIDER8('parado', 'raiva', { semGesto: true }), LX, LZ, 1.82, { olhaPara: DV, caminhar: api.t * 0.9, velocidade: 0.6, luz: LUZ_FOGO })) },
      ], { cena: { publico: 0, escuro: 0.3 }, fim: () => {
        RefFx.visaoFera(ctx, 1, api.t);
        if (rl && rl.pontoMundo) { const c = rl.pontoMundo('tronco', [0, 0]), R = rl.escalaPx * 2.2 * (1 + 0.08 * Math.sin(api.t * 8)); ctx.save(); ctx.strokeStyle = '#FF4A2A'; ctx.lineWidth = 6; ctx.setLineDash([24, 14]); ctx.lineDashOffset = -api.t * 80; ctx.beginPath(); ctx.arc(c.x, c.y, R, 0, TAU); ctx.stroke(); ctx.setLineDash([]); ctx.restore(); placaNivel(ctx, c.x, c.y - R - 40, 'LÍDER · NV 41', '#FF4A2A', 1); }
      } });
      tag(ctx, 36, 60, 'VISÃO DA FERA', '#FFC46A'); relogio8(ctx, api, 'vendo', u);
    },
    // 11) "Esquerda!": o Davi vira e bloqueia no escuro — o choque das lâminas ilumina os dois por um instante
    esquerda(ctx, u, d, api) {
      const cam = camFos(api, { x: -0.2, y: 1.5, z: 9.7, yaw: 0.02, cy: 920, f: 1250, mov: false });
      const T = 0.75, vira = api.fase(0.3, T, 'entra'), ang = mix(-0.4, -1.0, vira), kc = (u - T) / 0.55, luz = kc > 0 && kc < 1 ? 1 - kc : 0;
      espada(api, ang, 1.3);
      const lx = mix(-2.4, -1.05, api.fase(0.35, T)), H = window.__h8e || (window.__h8e = []); let rd, rl;
      const ents = [{ f: () => (rd = api.personagem3d(cam, DAVI8({ braco_d: mix(30, 70, vira), antebraco_d: mix(-60, -70, vira), braco_e: -40, antebraco_e: 30, cabeca: -4 }, vira > 0.5 ? 'determinado' : 'medo'), DV[0], DV[1], 1.76, { olhaPara: [-3, DV[1]], luz: LUZ_FOGO })), cor: SOMBRA },
        { f: () => (rl = api.personagem3d(cam, LIDER8(LIDER_GOLPE(cl((u - 0.2) / 0.9)), 'raiva', { semGesto: true }), lx, 11.9, 1.82, { olhaPara: DV, luz: LUZ_FOGO })), cor: SOMBRA }];
      // fantasmas do avanço do líder (técnica da referência)
      if (u > 0.4 && u < T + 0.05) for (let j = 1; j <= 3; j++) { const kj = cl((u - j * 0.05 - 0.35) / (T - 0.35)), xj = mix(-2.4, -1.05, kj * kj * (3 - 2 * kj)); ents.push({ f: () => api.personagem3d(cam, LIDER8(LIDER_GOLPE(cl((u - j * 0.05 - 0.2) / 0.9)), 'raiva', { semGesto: true }), xj, 11.9, 1.82, { olhaPara: DV, luz: LUZ_FOGO }), cor: 'rgba(150,100,255,0.6)', alfa: 0.35 - j * 0.08 }); }
      fos(ctx, api, cam, ents, { cena: ESCURO, fim: () => {
        const lam = laminaDavi(rd, ang);
        const lq = rl && rl.pontoMundo ? rl.pontoMundo('cabeca', [0, 0]) : null;
        RefFx.escuro(ctx, 1, [...(lam ? [{ x: lam.meio[0], y: lam.meio[1], r: 380 + 700 * luz, a: 0.85, cor: '255,80,60' }] : []), ...(lq ? [{ x: lq.x, y: lq.y + 120, r: 300 + 300 * luz, a: 0.35 + 0.5 * luz, cor: '160,100,255' }] : [])], { max: 0.86 });
        brilhoLamina(ctx, api, lam, 1); const ad = adagaMao(ctx, api, rl, mix(0.2, -1.6, api.fase(0.4, T)), { halo: 0.3, escuro: true });
        if (lam) choque(ctx, lam.meio[0] - 30, lam.meio[1], kc);
      } });
      if (luz > 0.6) api.tremor(10 * luz);
      relogio8(ctx, api, 'esquerda', u);
    },
    // 12) "Atrás de você!": o Davi gira e corta para trás; o líder salta para longe (fantasmas roxos do salto)
    atras(ctx, u, d, api) {
      const cam = camFos(api, { x: 0.6, y: 1.45, z: 9.2, yaw: 0, cy: 930, f: 1050, mov: false });
      const gira = api.fase(0.55, 1.0, 'entra'), ang = mix(-0.4, 2.0, gira), T = 1.0, kc = (u - T) / 0.55, luz = kc > 0 && kc < 1 ? 1 - kc : 0;
      espada(api, ang, 1.4);
      const salto = cl((u - T) / 0.7), Lp = (s) => [mix(0.4, 1.6, s), 0.9 * Math.sin(Math.PI * s), mix(13.0, 14.8, s)];
      let rd, rl; const ents = [{ f: () => (rd = api.personagem3d(cam, DAVI8({ braco_d: mix(30, 110, gira), antebraco_d: mix(-60, -10, gira), braco_e: -40, antebraco_e: 30 }, gira > 0.3 ? 'raiva' : 'medo'), DV[0], DV[1], 1.76, { rumo: mix(0.1, Math.PI + 0.4, gira), luz: LUZ_FOGO })), cor: SOMBRA }];
      const poseL = (s) => (s <= 0 ? LIDER_GOLPE(cl((u - 0.2) / 1.0)) : { braco_d: 120, antebraco_d: -30, braco_e: -120, antebraco_e: 30, coxa_d: -30, canela_d: 50, coxa_e: 20, canela_e: 30, tronco: -10 });
      { const P = Lp(salto); ents.push({ f: () => (rl = api.personagem3d(cam, LIDER8(poseL(salto), salto > 0 ? 'espanto' : 'raiva', { semGesto: true }), P[0], P[2], 1.82, { y: P[1], olhaPara: DV, luz: LUZ_FOGO })), cor: SOMBRA }); }
      if (salto > 0 && salto < 1) for (let j = 1; j <= 3; j++) { const sj = Math.max(0, salto - j * 0.07), P = Lp(sj); ents.push({ f: () => api.personagem3d(cam, LIDER8(poseL(sj), 'espanto', { semGesto: true }), P[0], P[2], 1.82, { y: P[1], olhaPara: DV, luz: LUZ_FOGO }), cor: 'rgba(150,100,255,0.6)', alfa: 0.36 - j * 0.09 }); }
      const H = window.__h8t || (window.__h8t = { p: [] });
      fos(ctx, api, cam, ents, { cena: ESCURO, fim: () => {
        const lam = laminaDavi(rd, ang);
        const lq = rl && rl.pontoMundo ? rl.pontoMundo('tronco', [0, 0]) : null;
        RefFx.escuro(ctx, 1, [...(lam ? [{ x: lam.meio[0], y: lam.meio[1], r: 420 + 700 * luz, a: 0.85, cor: '255,80,60' }] : []), ...(lq ? [{ x: lq.x, y: lq.y, r: 320 + 300 * luz, a: 0.35 + 0.5 * luz, cor: '160,100,255' }] : [])], { max: 0.86 });
        if (lam && gira > 0.05 && gira < 1) { H.p.push(lam.ponta); if (H.p.length > 9) H.p.shift(); rastroCor(ctx, H.p, '255,80,60', 80); } else if (gira <= 0.05 || u > T + 0.2) H.p = [];
        brilhoLamina(ctx, api, lam, 1); adagaMao(ctx, api, rl, salto > 0 ? -0.6 : 0.3, { halo: 0.3, escuro: true });
        if (lam) choque(ctx, lam.ponta[0], lam.ponta[1], kc);
      } });
      if (luz > 0.6) api.tremor(12 * luz);
      relogio8(ctx, api, 'atras', u);
    },
    // 13) o líder, com raiva, iluminado só pela adaga: "Você nem consegue me ver!"
    naove(ctx, u, d, api) {
      const cam = camFos(api, { x: 0.6, y: 1.4, z: 12.0, yaw: 0, cy: 900, f: 1000, mov: false }); fosFundo(ctx, api, cam, { desfoque: 14, publico: 0, cena: ESCURO });
      {
        const rl = close(api, LIDER8({ braco_d: 70, antebraco_d: -125, mao_d: -20, braco_e: -20, antebraco_e: 30, cabeca: 3 }, exprTempo(u, [[0, 'raiva'], [1.4, expr('rindo', { olhar: [0, 0.004] })]]), { fala: true, semGesto: true }), 540, 720, 300, { luz: LUZ_ROXA });
        const m = rl && rl.pontoMundo ? rl.pontoMundo('mao_d', [0, 0.1]) : { x: 540, y: 1100 };
        RefFx.escuro(ctx, 1, [{ x: m.x, y: m.y - 220, r: 620, a: 0.9, cor: '160,100,255' }]);
        Valdor.adagaEpica(ctx, m.x, m.y, 560, api.t, -0.15 + Math.sin(api.t * 1.3) * 0.04, { pega: true, brilho: 1.1, halo: 0.7 }); punhoArma(ctx, m.x, m.y, rl.escalaPx, -0.15 + Math.sin(api.t * 1.3) * 0.04, PELE_LIDER());
      }
      camFx(ctx, api, { zoom: 1 + 0.07 * api.fase(0, d), cy: 800 });
      MagiaFx.particulas(ctx, 0, 400, W, 1200, api.t, '170,110,255', 0.6, 26);
      relogio8(ctx, api, 'naove', u);
    },
    // 14) o Davi fecha os olhos, calmo: "Eu não preciso." — atrás dele, os olhos acesos do Téo
    preciso(ctx, u, d, api) {
      const cam = camFos(api, { x: 0.3, y: 1.3, z: 12.6, yaw: 0, cy: 900, f: 1000, mov: false }); fosFundo(ctx, api, cam, { desfoque: 12, publico: 0, cena: ESCURO });
      // a fera ao fundo (pequena, silhueta) — só os olhos aparecem
      const rfera = api.personagem(fera(firme(MOV().respira(api.t, 'frente'))), 820, 1020, 760, { semRosto: true });
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = 'rgba(3,2,8,0.92)'; ctx.fillRect(0, 0, W, H); ctx.restore();
      espada(api, -0.3, 1.2);
      {
        const rd = close(api, DAVI8({ braco_d: 30, antebraco_d: -112, braco_e: -40, antebraco_e: 30, cabeca: 2 }, expr('determinado', { palpebra: 1 }), { fala: true }), 460, 860, 330, { luz: LUZ_RUBRA8 });
        const lam = laminaDavi(rd, -0.3), c = rd && rd.pontoMundo ? rd.pontoMundo('cabeca', [0, -0.4]) : { x: 460, y: 700 };
        RefFx.escuro(ctx, 1, [...(lam ? [{ x: lam.meio[0], y: lam.meio[1], r: 560, a: 0.9, cor: '255,80,60' }] : []), { x: c.x, y: c.y, r: 300, a: 0.5 }]);
        brilhoLamina(ctx, api, lam, 1);
      }
      olhosFera(ctx, rfera, 26, api.fase(0.3, 0.7), api.t);
      camFx(ctx, api, { zoom: 1 + 0.06 * api.fase(0, d), cx: 480, cy: 900 });
      relogio8(ctx, api, 'preciso', u);
    },
    // 15) montagem: a luta no escuro em cortes rápidos, o relógio da mãe voando de 03:55 até 00:15
    montagem(ctx, u, d, api) {
      const n = 5, i = Math.min(n - 1, Math.floor(u / (d / n))), v = (u - i * (d / n)) / (d / n);
      const cams = [{ x: 0.2, y: 1.5, z: 9.6, yaw: 0, cy: 930, f: 1150 }, { x: -1.4, y: 1.9, z: 9.8, yaw: 0.1, cy: 900, f: 1200 }, { x: 0.9, y: 1.4, z: 10.0, yaw: -0.08, cy: 940, f: 1300 }, { x: -0.4, y: 1.2, z: 9.2, yaw: 0.05, cy: 980, f: 1000 }, { x: 0.3, y: 2.6, z: 8.0, yaw: 0, cy: 900, f: 950 }];
      const cam = camFos(api, { ...cams[i], mov: { orbita: 0.08, empurra: 0.06, sobe: 0, dist: 3 } });
      const T = 0.45, kc = (v - T) / 0.5, luz = kc > 0 && kc < 1 ? 1 - kc : 0, ang = i % 2 ? mix(-0.3, 1.2, api.ease.entra(cl(v / T))) : mix(0.4, -1.3, api.ease.entra(cl(v / T)));
      espada(api, ang, 1.4);
      const Dp = [[0.1, 11.6], [0.6, 11.8], [-0.2, 11.6], [0.4, 11.4], [0.0, 11.8]][i], Lp = [[-0.9, 12.2], [1.4, 12.6], [1.0, 12.3], [-1.0, 12.0], [1.2, 12.9]][i], Fp = [[1.9, 13.2], [-1.3, 12.6], [-1.8, 13.4], [1.9, 12.9], [-1.8, 13.4]][i];
      let rd, rl, rf; const ents = [
        { f: () => (rd = api.personagem3d(cam, DAVI8({ braco_d: mix(30, 110, cl(v / T)), antebraco_d: -40, braco_e: -40, antebraco_e: 30 }, 'raiva'), Dp[0], Dp[1], 1.76, { olhaPara: Lp, luz: LUZ_FOGO })), cor: SOMBRA },
        { f: () => (rl = api.personagem3d(cam, LIDER8(LIDER_GOLPE(cl(v * 1.1)), 'raiva', { semGesto: true }), Lp[0], Lp[1], 1.82, { olhaPara: Dp, luz: LUZ_FOGO, y: i === 3 ? 0.7 * Math.sin(Math.PI * cl(v * 1.4)) : 0 })), cor: SOMBRA },
        feraEntrada(api, cam, firme(i === 1 ? MOV().garra(cl(v * 1.2), api.t) : MOV().respira(api.t, 'frente'), 1.1), Fp[0], Fp[1], (x) => { rf = x; }, { op: { olhaPara: Lp } }),
      ];
      fos(ctx, api, cam, ents, { cena: ESCURO, fim: () => {
        const lam = laminaDavi(rd, ang);
        const lq = rl && rl.pontoMundo ? rl.pontoMundo('tronco', [0, 0]) : null;
        RefFx.escuro(ctx, 1, [...(lam ? [{ x: lam.meio[0], y: lam.meio[1], r: 420 + 600 * luz, a: 0.85, cor: '255,80,60' }] : []), ...(lq ? [{ x: lq.x, y: lq.y, r: 340, a: 0.45 + 0.4 * luz, cor: '160,100,255' }] : [])], { max: 0.84 });
        brilhoLamina(ctx, api, lam, 1); adagaMao(ctx, api, rl, mix(0.3, -1.4, cl(v * 1.5)), { halo: 0.3, escuro: true }); olhosFera(ctx, rf, 26, 1, api.t);
        if (lam) choque(ctx, lam.ponta[0], lam.ponta[1], kc);
        RefFx.linhas(ctx, W / 2, H * 0.5, 0.12, { n: 40, cor: '255,255,255', buraco: 520, seed: i * 9 });
      } });
      if (luz > 0.6) api.tremor(10 * luz);
      // o relógio grande no meio, correndo
      const s = segMae('montagem', u); visor(ctx, 540, 300, 620, 220, '#FF5A4A', 1); api.texto(fmt(s), 540, 306, 130, { cor: '#FF6A5A' });
      ctx.save(); ctx.globalAlpha = 0.35; api.texto(fmt(s + 3), 540, 306 - 40, 130, { cor: '#FF6A5A' }); ctx.restore();
    },
    // 16) "Agora, Téo!": a fera sai do escuro, a garra acerta a mão do líder (quadro de impacto) e a adaga voa em câmera lenta
    agora(ctx, u, d, api) {
      const cam = camFos(api, { x: 0.3, y: 1.45, z: 9.0, yaw: 0, cy: 950, f: 1000, mov: { orbita: 0.03, empurra: 0.08, sobe: 0, dist: 4 } });
      const T = 1.0, kg = cl((u - 0.55) / 0.7), r = firme(MOV().garra(kg, api.t), 1.2), pula = api.fase(0.55, T, 'entra');
      const FX = mix(2.9, 1.7, pula), FZ = mix(14.2, 13.4, pula), kv = remap(u, [[0, 0], [T, 0], [T + 0.25, 0.18], [3.4, 0.62]]);
      espada(api, -0.6, 1.3);
      let rd, rl, rf; const ents = [
        { f: () => (rd = api.personagem3d(cam, DAVI8({ braco_d: 60, antebraco_d: -40, braco_e: -60, antebraco_e: 20 }, u < 0.7 ? 'raiva' : 'determinado', { fala: true }), -1.1, 11.3, 1.76, { olhaPara: LD, luz: LUZ_FOGO })), cor: SOMBRA },
        { f: () => (rl = api.personagem3d(cam, LIDER8(u < T ? { braco_d: 60, antebraco_d: -60, braco_e: -30, antebraco_e: 40 } : { braco_d: 150, antebraco_d: -10, braco_e: -60, antebraco_e: 30, tronco: -10, cabeca: -6 }, u < T ? 'raiva' : 'espanto', { semGesto: true }), 0.6, 13.1, 1.82, { olhaPara: [-1.1, 11.3], luz: LUZ_FOGO })), cor: SOMBRA },
        feraEntrada(api, cam, r, FX, FZ, (x) => { rf = x; }, { op: { olhaPara: [0.6, 13.1], y: 0.5 * Math.sin(Math.PI * pula) } }),
      ];
      if (pula > 0 && pula < 1) for (let j = 1; j <= 3; j++) { const pj = Math.max(0, pula - j * 0.12); ents.push({ f: () => api.personagem3d(cam, fera(r), mix(2.9, 1.7, pj), mix(14.2, 13.4, pj), 2.6, { olhaPara: [0.6, 13.1], y: 0.5 * Math.sin(Math.PI * pj), luz: LUZ_LUA }), cor: 'rgba(255,170,80,0.55)', alfa: 0.32 - j * 0.08 }); }
      const H8 = window.__h8g || (window.__h8g = { p: [] });
      fos(ctx, api, cam, ents, { cena: ESCURO, fim: () => {
        const lam = laminaDavi(rd, -0.6), a = rl && rl.pontoMundo ? rl.pontoMundo('mao_d', [0, 0.1]) : null, av = adagaVoando(ctx, api, cam, kv, {});
        const luzes = [...(lam ? [{ x: lam.meio[0], y: lam.meio[1], r: 420, a: 0.85, cor: '255,80,60' }] : []), ...(u < T && a ? [{ x: a.x, y: a.y - 60, r: 320, a: 0.85, cor: '160,100,255' }] : []), ...(av ? [{ x: av.x, y: av.y, r: 420, a: 0.9, cor: '160,100,255' }] : [])];
        const fc = rf && rf.pontoMundo ? rf.pontoMundo('tronco', [0, 0]) : null; if (fc) luzes.push({ x: fc.x, y: fc.y, r: 520, a: 0.55, cor: '255,190,110' });
        RefFx.escuro(ctx, 1, luzes, { max: 0.8 });
        // a adaga volta a ser desenhada por cima do escuro
        if (u < T) adagaMao(ctx, api, rl, 0.4, { halo: 0.5, escuro: true }); else adagaVoando(ctx, api, cam, kv, {});
        brilhoLamina(ctx, api, lam, 1); olhosFera(ctx, rf, 30, 1, api.t);
        if (rf && rf.pontoMundo && r.fx && r.fx.rastro && r.fx.rastro.length) { const pt = rf.pontoMundo('mao_d', [0, 0.75]); H8.p.push([pt.x, pt.y]); if (H8.p.length > 8) H8.p.shift(); FeraFx.rastro(ctx, H8.p); } else H8.p = [];
        if (pula > 0.2 && pula < 1 && rf && rf.pontoMundo) { const c = rf.pontoMundo('tronco', [0, 0]); RefFx.linhas(ctx, c.x, c.y, 0.35, { n: 40, cor: '255,200,120', buraco: 380, seed: 4 }); }
        if (a) RefFx.impacto(ctx, a.x, a.y, (u - T) / 0.3, { r: 260 });
      } });
      if (u > T && u < T + 0.35) api.tremor(16 * (1 - (u - T) / 0.35));
      relogio8(ctx, api, 'agora', u);
    },
    // 17) a adaga crava na areia: o sol negro racha e some, as chamas voltam a acender uma a uma
    luz(ctx, u, d, api) {
      const cam = camFos(api, { x: 0.2, y: 0.95, z: 8.6, yaw: 0, cy: 1150, f: 880, mov: { orbita: 0.03, empurra: 0.05, sobe: 0, dist: 6 } });
      const kv = remap(u, [[0, 0.62], [0.25, 1]]), some = api.fase(0.3, 1.0), acende = 1 - api.fase(0.4, 2.0), esc = 1 - api.fase(0.3, 1.5); let rl, rd, rf;
      espada(api, -0.5, 1.0);
      const ents = [
        { f: () => (rl = api.personagem3d(cam, LIDER8({ braco_d: 40, antebraco_d: -70, mao_d: 20, braco_e: -20, antebraco_e: 30, cabeca: 10 }, 'espanto', { semGesto: true }), 0.9, 14.4, 1.82, { rumo: -0.2, luz: LUZ_FOGO })), cor: QUENTE },
        { f: () => (rd = api.personagem3d(cam, DAVI8({ braco_d: 30, antebraco_d: -50, braco_e: -40, antebraco_e: 30, cabeca: 8 }, 'espanto'), -0.95, 11.7, 1.76, { olhaPara: ADAGA_ATE, luz: LUZ_FOGO })), cor: QUENTE },
        feraEntrada(api, cam, firme(MOV().respira(api.t, 'frente')), 1.9, 12.6, (r) => { rf = r; }, { cor: QUENTE, luz: LUZ_FOGO, op: { olhaPara: ADAGA_ATE } }),
      ];
      fos(ctx, api, cam, ents, { cena: { publico: 0.6, escuro: esc * 0.9, apagadas: acende }, noChao: (g) => { if (u > 0.25) { const q = cam.p(ADAGA_ATE[0], 0, ADAGA_ATE[2]); FeraFx.poeira(g, q.x, q.y, cl((u - 0.25) / 1.0), 260); } }, fim: () => {
        const q = cam.p(ADAGA_ATE[0], 0.3, ADAGA_ATE[2]), sx = 540, sy = 380;
        RefFx.escuro(ctx, esc * 0.92, [{ x: q.x, y: q.y, r: 360, a: 0.9, cor: '160,100,255' }, { x: sx, y: sy, r: 600, a: 0.7 * (1 - some), cor: '160,100,255' }]);
        if (some < 1) { RefFx.solNegro(ctx, sx, sy, 170 * (1 + 0.4 * some), 1 - some, api.t); if (some > 0) { ctx.save(); ctx.strokeStyle = `rgba(255,240,255,${1 - some})`; ctx.lineWidth = 6; for (let i = 0; i < 7; i++) { const a = i * 0.9 + 0.3; ctx.beginPath(); ctx.moveTo(sx, sy); ctx.lineTo(sx + Math.cos(a) * 200 * (0.5 + some), sy + Math.sin(a) * 200 * (0.5 + some)); ctx.stroke(); } ctx.restore(); } }
        if (kv < 1) adagaVoando(ctx, api, cam, kv, {}); else { const p = cam.p(ADAGA_ATE[0], 0.28, ADAGA_ATE[2]); Valdor.adagaEpica(ctx, p.x, p.y, 0.55 * p.s, api.t, 2.6, { brilho: 1.1, halo: 0.6 }); }
        olhosFera(ctx, rf, 24, esc, api.t);
      } });
      MagiaFx.clarao(ctx, 1 - cl((u - 0.3) / 0.35) - (u < 0.3 ? 1 : 0), '255,230,200');
      if (u > 0.25 && u < 0.5) api.tremor(6);
      relogio8(ctx, api, 'luz', u);
    },
    // 18) o anunciador: "A Adaga Eclipse tá no chão!" → a adaga brilhando na areia, todo mundo olhando
    chao(ctx, u, d, api) {
      if (u < 1.2) {
        const C = V().FOS.camarote, cam = camFos(api, { x: -0.6, y: C.y + 1.5, z: C.z - 3.0, cy: 1150, f: 1150, mov: { orbita: 0.04, empurra: 0.1, sobe: 0, dist: 3 } });
        fos(ctx, api, cam, [{ f: () => api.personagem3d(cam, { ...ANUN, opcoes: { brilho: 0.8 + 0.2 * Math.sin(api.t * 25) }, pose: { braco_d: 120, antebraco_d: -40, braco_e: -60, antebraco_e: 30 }, expressao: 'espanto', voz: 'anunciador' }, C.x - 0.6, C.z - 0.4, 1.86, { y: C.y, rumo: 0.2, luz: LUZ_FOGO }), cor: QUENTE }], { cena: { publico: 1 }, luzes: [{ x: C.x, y: C.y + 2.2, z: C.z - 1.6, cor: '#FFB060', forca: 1.8, raio: 9 }] });
        relogio8(ctx, api, 'chao', u);
        return;
      }
      // câmera rente à areia: a adaga grande na frente, o líder e a fera ao fundo olhando para ela
      const cam = camFos(api, { x: -0.1, y: 0.45, z: 10.4, yaw: 0, cy: 900, f: 1000, mov: { orbita: 0.04, empurra: 0.08, sobe: 0, dist: 2 } });
      fos(ctx, api, cam, [
        { f: () => api.personagem3d(cam, LIDER8({ braco_d: 30, antebraco_d: -60, braco_e: -20, antebraco_e: 30, cabeca: 14 }, 'raiva', { semGesto: true }), 1.2, 14.8, 1.82, { olhaPara: ADAGA_ATE, luz: LUZ_FOGO }), cor: QUENTE },
        feraEntrada(api, cam, firme(MOV().respira(api.t, 'frente')), -1.9, 14.2, null, { cor: QUENTE, luz: LUZ_FOGO, op: { olhaPara: ADAGA_ATE } }),
      ], { folgaFoco: 0.5, cena: { publico: 1 } });
      const x = 560, y = 1180, s = 820;
      Valdor.brilhoRadial(ctx, x, y, 520, '155,92,255', 0.6); Valdor.adagaEpica(ctx, x, y, s, api.t, 1.42, { brilho: 1.1 + 0.2 * Math.sin(api.t * 5), halo: 0.7 });
      MagiaFx.faiscas(ctx, x, y, 300, api.t, '190,140,255', 0.8, { n: 16, ciclo: 1.4, abre: 6.28, sobe: 0.6 });
      const k = api.fase(1.3, 1.6, 'volta'); if (k > 0) Valdor.etiqueta(ctx, 540, 1420, 'R$ 15.000', AMARELO, k, { tam: 84 });
      relogio8(ctx, api, 'chao', u);
    },
    // 19) visão do Davi: a adaga na areia, a mão dele indo até ela — quinze mil reais a um passo
    passo(ctx, u, d, api) { povAdaga(ctx, api, 'passo', u, mix(0, 0.72, api.fase(0.3, d)), {}); },
    // 20) 3 · 2 · 1 · 0: o relógio da mãe zera com a mão a centímetros da adaga
    zero(ctx, u, d, api) {
      povAdaga(ctx, api, 'zero', u, mix(0.72, 0.86, api.fase(0, 3.0)), { semRelogio: true });
      const n = Math.floor(u), k = u - n;
      if (n < 3) RefFx.numero(ctx, String(3 - n), 540, 760, 460, k, '#FFFFFF');
      else { RefFx.numero(ctx, '0', 540, 760, 460, Math.min(0.84, k), '#FF5A4A'); ctx.save(); ctx.fillStyle = `rgba(255,40,30,${0.35 * (1 - Math.min(1, k * 2))})`; ctx.fillRect(0, 0, W, H); ctx.restore(); }
      const s = Math.max(0, 3 - u); cronometro(ctx, api, 540, 300, s, 1, 90);
    },
    // 21) tela dividida: em cima a mão da mãe chegando no capacete; embaixo a mão do Davi parada sobre a adaga
    mae(ctx, u, d, api) {
      const vem = api.fase(0.2, 2.2);
      dividir(ctx, api, () => {
        quarto6(ctx, api, { x: 0.1, y: 1.3, z: 0.4, yaw: 0.1 }, { portaAberta: 1, desfoque: 8 });
        const rd = close(api, DAVI7(SEGURA, expr('neutro', { palpebra: 0.9 })), 400, 900, 260, { luz: LUZ_QUARTO });
        if (rd && rd.pontoMundo) { const c = rd.pontoMundo('cabeca', [0, -0.55]); capacete(ctx, c.x, c.y, rd.escalaPx * 1.75, { yaw: 0.25, pitch: 0.05, rolo: 0, luz: 0.6 + 0.3 * Math.sin(api.t * 6) }); }
        close(api, MAE7({ braco_d: mix(10, 80, vem), antebraco_d: mix(-20, -10, vem), mao_d: 0, braco_e: -15, antebraco_e: 110, cabeca: 4, tronco: -4 * vem }, exprTempo(u, [[0, 'serio'], [1.2, { ...window.EXPRESSOES_PADRAO.serio, olhar: [-0.01, 0.004] }]]), { fala: true }), mix(980, 880, vem), 860, 250, { luz: LUZ_QUARTO });
      }, () => { povAdaga(ctx, api, 'mae', u, 0.86, { semRelogio: true, congela: true }); }, { oa: 400, ob: 620 });
      tag(ctx, 36, 40, 'VIDA REAL', '#9FD0FF'); tag(ctx, 36, 1000, 'NO JOGO', '#FFB070');
      const pis = Math.sin(api.t * 10) > 0 ? 1 : 0.5; cronometro(ctx, api, 540, 960, 0, pis, 60);
    },
    // 22) cartela: "PARTE 8" por cima da última cena
    parte(ctx, u, d, api) {
      povAdaga(ctx, api, 'parte', u, 0.86, { semRelogio: true, congela: true, semEtiqueta: true });
      const L = api.camada(); L.getContext('2d').drawImage(ctx.canvas, 0, 0); api.desfocar(L, 10); ctx.drawImage(L, 0, 0);
      ctx.fillStyle = 'rgba(20,8,24,0.55)'; ctx.fillRect(0, 0, W, H);
      const k = api.fase(0, 0.35, 'volta'); zoomEm(ctx, 540, 760, k, () => { api.texto('PARTE', 540, 680, 120); api.texto('8', 540, 850, 230, { cor: AMARELO }); });
      const k2 = api.fase(0.4, 0.75, 'volta'); zoomEm(ctx, 540, 1130, k2, () => { api.texto('SEGUE PRA VER', 540, 1090, 84); api.texto('A PARTE 9', 540, 1190, 96, { cor: AMARELO }); });
    },
  };
  // visão do Davi olhando para baixo: a adaga na areia, o líder caído ao fundo, a fera do lado; maoK = quanto a mão já avançou
  function povAdaga(ctx, api, id, u, maoK, o = {}) {
    const bal = o.congela ? 0 : 1;
    const cam = camFos(api, { x: 0.1 + 0.01 * Math.sin(api.t * 1.3) * bal, y: 1.62 + 0.01 * Math.sin(api.t * 2.1) * bal, z: 11.0, yaw: 0.01, cy: 330, f: 1000, mov: false });
    fos(ctx, api, cam, [
      { f: () => api.personagem3d(cam, LIDER8(POSE_AGACHA, 'raiva', { semGesto: true }), 1.1, 14.3, 1.82, { olhaPara: ADAGA_ATE, luz: LUZ_FOGO }), cor: QUENTE },
      feraEntrada(api, cam, firme(MOV().respira(api.t, 'frente')), -1.15, 14.0, null, { cor: QUENTE, luz: LUZ_FOGO, op: { olhaPara: ADAGA_ATE } }),
    ], { folgaFoco: 1, cena: { publico: 1 }, fim: () => {
      const p = cam.p(ADAGA_ATE[0], 0.05, ADAGA_ATE[2]);
      Valdor.brilhoRadial(ctx, p.x, p.y, 0.9 * p.s, '155,92,255', 0.7); Valdor.adagaEpica(ctx, p.x, p.y, 0.62 * p.s, api.t, 1.45, { brilho: 1.1 + 0.2 * Math.sin(api.t * 5), halo: 0.6 });
      if (!o.semEtiqueta) Valdor.etiqueta(ctx, p.x, p.y - 0.42 * p.s, 'R$ 15.000', AMARELO, 1, { tam: 60 });
      maoPOV(ctx, maoK, o.congela ? 0 : api.t);
      const v = ctx.createRadialGradient(W / 2, H * 0.55, H * 0.3, W / 2, H * 0.55, H * 0.75); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(6,2,10,0.6)'); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
    } });
    if (!o.semRelogio) relogio8(ctx, api, id, u);
  }

  // ===== CAPA DO POST (feed / Reels): close grande + faixa de pincel preta com o título (modelo pedido pelo autor) =====
  // Tudo que importa fica no meio 3:4 (y 240–1680), que é o recorte da grade do perfil.
  function faixaPincel(ctx, cx, cy, w, h, rot, seed, cor = '#0A090D') {
    let r = seed; const rnd = () => ((r = (r * 9301 + 49297) % 233280) / 233280);
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot);
    const borda = (y0, sinal) => { const pts = []; const n = 46; for (let i = 0; i <= n; i++) { const f = i / n, x = -w / 2 + f * w, afina = Math.pow(Math.sin(Math.PI * f), 0.18); pts.push([x, sinal * (h / 2) * afina + (rnd() - 0.5) * h * 0.05]); } return pts; };
    const cima = borda(0, -1), baixo = borda(0, 1).reverse();
    ctx.fillStyle = cor; ctx.beginPath(); ctx.moveTo(...cima[0]); for (const q of cima) ctx.lineTo(...q); for (const q of baixo) ctx.lineTo(...q); ctx.closePath(); ctx.fill();
    // fiapos do pincel nas pontas (cerdas)
    ctx.strokeStyle = cor; ctx.lineCap = 'round';
    for (let i = 0; i < 16; i++) { const y = (rnd() - 0.5) * h * 0.7, lado = rnd() < 0.55 ? 1 : -1, x0 = lado * w * 0.44, x1 = lado * (w * 0.5 + rnd() * w * 0.06); ctx.lineWidth = 3 + rnd() * h * 0.05; ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x1, y + (rnd() - 0.5) * 10); ctx.stroke(); }
    // respingos
    ctx.fillStyle = cor; for (let i = 0; i < 10; i++) { const x = (rnd() - 0.5) * w * 1.05, y = (rnd() < 0.5 ? -1 : 1) * h * (0.55 + rnd() * 0.25); ctx.beginPath(); ctx.arc(x, y, 2 + rnd() * 7, 0, TAU); ctx.fill(); }
    // textura seca do pincel
    ctx.globalCompositeOperation = 'source-atop'; ctx.strokeStyle = 'rgba(255,255,255,0.035)';
    for (let i = 0; i < 26; i++) { const y = (rnd() - 0.5) * h * 0.9; ctx.lineWidth = 1 + rnd() * 3; ctx.beginPath(); ctx.moveTo(-w * 0.45, y); ctx.lineTo(w * 0.45, y + (rnd() - 0.5) * 6); ctx.stroke(); }
    ctx.restore();
  }
  function tituloPincel(ctx, txt, cx, cy, tam, rot, cor = '#FFFFFF', o = {}) {
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.transform(1, 0, -0.16, 1, 0, 0);
    ctx.font = `${tam}px Anton, Inter`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    if (o.espaco) ctx.letterSpacing = o.espaco + 'px';
    ctx.lineJoin = 'round'; ctx.strokeStyle = 'rgba(0,0,0,0.9)'; ctx.lineWidth = tam * 0.06; ctx.strokeText(txt, 0, 0);
    ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowOffsetY = tam * 0.04; ctx.shadowBlur = tam * 0.05;
    ctx.fillStyle = cor; ctx.fillText(txt, 0, 0); ctx.restore();
  }
  window.PLANOS.capaPost = function (ctx, u, d, api) {
    // fundo: arena do Fosso desfocada, fogo quente embaixo e roxo do eclipse em cima
    const cam = camFos(api, { x: 0.3, y: 1.6, z: 12.0, yaw: 0, cy: 860, f: 900, mov: false });
    fosFundo(ctx, api, cam, { desfoque: 16, publico: 1 });
    ctx.save(); const gr = ctx.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, 'rgba(40,10,70,0.75)'); gr.addColorStop(0.5, 'rgba(20,6,30,0.25)'); gr.addColorStop(1, 'rgba(10,4,12,0.55)'); ctx.fillStyle = gr; ctx.fillRect(0, 0, W, H); ctx.restore();
    // a fera no escuro atrás: só os olhos acesos
    ctx.save(); ctx.globalAlpha = 0.9; Noite.olhos(ctx, [[790, 430], [870, 436]], 34, 1, 0.3); ctx.restore();
    // a Adaga Eclipse do líder entrando pela direita, apontada pro Davi
    Valdor.brilhoRadial(ctx, 900, 1080, 520, '155,92,255', 0.8);
    // o Davi em close, assustado, segurando a Lâmina Rubra
    espada(api, -0.38, 1.4);
    const rd = close(api, DAVI8({ braco_d: 30, antebraco_d: -112, braco_e: -40, antebraco_e: 30, cabeca: -6 }, expr('espanto', { olhar: [0.02, 0.004] })), 460, 780, 470, { luz: LUZ_RUBRA8 });
    const lam = laminaDavi(rd, -0.38); brilhoLamina(ctx, api, lam, 1.2); suor(ctx, rd, 0.4, 1);
    Valdor.adagaEpica(ctx, 930, 1130, 700, 0.6, -1.2, { brilho: 1.4, halo: 0.9 });
    MagiaFx.faiscas(ctx, 690, 1000, 300, 0.6, '190,140,255', 1, { n: 22, ciclo: 1.4, abre: 6.28, sobe: 0 });
    // contorno de luz roxa na borda direita do rosto (luz da adaga) e vinheta
    ctx.save(); const v = ctx.createRadialGradient(W / 2, H * 0.48, H * 0.25, W / 2, H * 0.48, H * 0.7); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(4,2,8,0.7)'); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H); ctx.restore();
    // título: faixa de pincel preta com VALDOR e, embaixo, PARTE 8
    faixaPincel(ctx, 540, 1370, 1000, 230, -0.06, 7);
    tituloPincel(ctx, 'VALDOR', 545, 1372, 200, -0.06, '#FFFFFF', { espaco: 6 });
    faixaPincel(ctx, 560, 1555, 560, 120, -0.06, 19);
    tituloPincel(ctx, 'PARTE 8', 562, 1556, 104, -0.06, '#FFD23F', { espaco: 4 });
  };
})();
