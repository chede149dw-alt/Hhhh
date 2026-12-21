// Teste de 10 s no estilo novo: cenário 3D + personagens 2D (recortes).
// Mini-história nossa: ninguém apostava no bode contra o Brutus; o bode lê o ombro e derruba com um golpe.
import { THREE, criarPalco, clamp, lerp, suave, saida, entrada, estouro, rnd } from '../base.js';
import { criarArena } from '../arena.js';
import { Recorte } from '../recorte.js';
import { desenhar as desenharP, figurante, BRUTUS, POSES } from '../elenco.js';

let P, A, bode, brutus, plateia = [];
const PL = { fps: 30, planos: [], inicio: [], total: 0 };
const Pr = () => window.Protagonista;
const U = () => window.UI, F = () => window.Efeitos;

// ---------------- tempo (mesma regra do motor antigo) ----------------
function blocosLegenda(fala, dur, inicio = 0.03) {
  if (!fala) return [];
  const pal = fala.split(/\s+/).filter(Boolean), blocos = [];
  let i = 0;
  while (i < pal.length) {
    let n = pal.length - i <= 4 ? pal.length - i : 3;
    if (pal.length - i - n === 1) n = 2;
    for (let k = 1; k < n; k++) if (/[.,!?:;…]$/.test(pal[i + k - 1]) && k >= 2) { n = k; break; }
    blocos.push(pal.slice(i, i + n).join(' ')); i += n;
  }
  const pesos = blocos.map((b) => b.length + 6), soma = pesos.reduce((s, v) => s + v, 0);
  let t = inicio; const util = Math.max(0.3, dur - inicio - 0.04);
  return blocos.map((b, k) => { const d = (util * pesos[k]) / soma; const o = { texto: b, t0: t, t1: t + d }; t += d; return o; });
}
export function configurar(d) {
  PL.fps = d.fps || 30;
  PL.planos = d.planos.map((p) => ({ ...p, dur: Math.max(p.min ?? 0, (p.voz ?? 0) + (p.folga ?? 0.15), p.dur ?? 0) }));
  let t = 0; PL.inicio = PL.planos.map((p) => { const s = t; t += p.dur; return s; });
  PL.total = Math.round(t * PL.fps);
  PL.planos.forEach((p) => { p.blocos = blocosLegenda(p.fala, p.voz ? p.voz + 0.05 : p.dur); });
  return { total: PL.total, tempos: PL.planos.map((p, i) => ({ id: p.id, inicio: PL.inicio[i], dur: p.dur })) };
}

// ---------------- preparo ----------------
export async function preparar(o) {
  P = criarPalco(o);
  A = criarArena(P.cena);
  bode = new Recorte(P.cena, { metros: 1.5, w: 1500, h: 1500 });
  brutus = new Recorte(P.cena, { metros: 1.5, w: 2400, h: 2000 });
  let k = 0;
  for (let fila = 0; fila < 3; fila++) for (let i = 0; i < 28; i++) {
    const a = (i / 28) * Math.PI * 2 + fila * 0.11, r = A.raioPlateia(fila) + (fila % 2) * 0.05;
    plateia.push({ rc: new Recorte(P.cena, { metros: 1.5, res: 0.35, estatico: true }), x: Math.sin(a) * r, z: Math.cos(a) * r, y: A.alturaPlateia(fila), sem: ++k, fase: (k * 0.37) % 1 });
  }
  if (!PL.planos.length) configurar({ fps: 30, planos: [{ id: 'abertura', min: 1.6 }, { id: 'brutus', min: 1.6 }, { id: 'esqdir', min: 1.35 }, { id: 'raiox', min: 2 }, { id: 'espera', min: 1.4 }, { id: 'golpe', min: 1.05 }, { id: 'fim', min: 1.7 }] });
}

// ---------------- utilidades ----------------
const ruido1 = (x) => { const i = Math.floor(x), f = x - i, s = (n) => { const v = Math.sin(n * 127.1) * 43758.5453; return v - Math.floor(v); }; const u = f * f * (3 - 2 * f); return s(i) * (1 - u) + s(i + 1) * u - 0.5; };
const lerpArr = (a, b, t) => a.map((v, i) => (Array.isArray(v) ? lerpArr(v, b[i], t) : lerp(v, b[i], t)));
const poseB = (a, b, t) => lerpArr(POSES[a] ?? a, POSES[b] ?? b, t);
const V = new THREE.Vector3();
let tremor = 0;

function camera(t, tl, { pos, olha, fov = 32, rolo = 0, chega = [0.12, -0.05, 0], deriva = 1 }) {
  const { cam } = P;
  const c = 1 - saida(tl / 0.45);
  const dx = ruido1(t * 0.6 + 3) * 0.05 * deriva, dy = ruido1(t * 0.5 + 9) * 0.035 * deriva;
  const sx = tremor ? ruido1(t * 40) * 0.09 * tremor : 0, sy = tremor ? ruido1(t * 43 + 5) * 0.09 * tremor : 0;
  cam.position.set(pos[0] + chega[0] * c + dx + sx, pos[1] + chega[1] * c + dy + sy, pos[2] + chega[2] * c);
  cam.up.set(0, 1, 0);
  cam.lookAt(olha[0] + dx * 0.6 + sx * 0.6, olha[1] + dy * 0.6 + sy * 0.6, olha[2]);
  cam.rotateZ(rolo + ruido1(t * 0.4 + 20) * 0.006 * deriva + (tremor ? ruido1(t * 37) * 0.02 * tremor : 0));
  cam.fov = fov; cam.updateProjectionMatrix();
}
// ponto do desenho (unidades do recorte) -> tela (px)
function tela(rc, px, py, espelho = false) {
  const k = rc.metros / 1000, yaw = rc.mesh.rotation.y, s = espelho ? -1 : 1, g = rc.grupo.position;
  V.set(g.x + Math.cos(yaw) * px * k * s, g.y - py * k, g.z - Math.sin(yaw) * px * k * s).project(P.cam);
  return [(V.x * 0.5 + 0.5) * P.largura, (-V.y * 0.5 + 0.5) * P.altura];
}

// ---------------- personagens ----------------
const BORDA = { borda: '#ffd6a0', bordaForca: 0.3, bordaDir: [-1, -0.2], luzDir: [1, 0.4] };
function poseBode(o = {}) {
  const E = Pr().EXPRESSOES;
  return Pr().mesclar({ ...BORDA, cabeca: { ...E[o.expr ?? 'tedio'], olharX: o.olharX ?? 0, olharY: o.olharY ?? 0, piscar: o.piscar ?? 0 } }, o.pose ?? {});
}
const GUARDA_BODE = { bracoE: { ombro: 0.35, cotovelo: 2.3, mao: 'punho' }, bracoD: { ombro: 0.3, cotovelo: 2.45, mao: 'punho' }, pernaE: { quadril: 0.16, joelho: 0.25 }, pernaD: { quadril: 0.16, joelho: 0.25 } };
let infoBrutus = null;
function atualizarBode(x, z, o = {}) {
  bode.atualizar({ x, z, y: o.y ?? 0, cam: P.cam, sol: A.sol, tom: o.tom ?? '#f4e6d4', inclinaCam: o.inclinaCam ?? 0, desenhar: (c) => Pr().desenhar(c, poseBode(o)) });
}
function atualizarBrutus(x, z, o = {}) {
  brutus.atualizar({
    x, z, y: o.y ?? 0, cam: P.cam, sol: A.sol, tom: o.tom ?? '#f4e6d4', inclinaCam: o.inclinaCam ?? 0, blob: o.blob ?? 1.2,
    desenhar: (c) => {
      if (o.gira) { c.translate(0, -560); c.rotate(o.gira); c.translate(0, 560); }
      infoBrutus = desenharP(c, { ...BRUTUS, vira: -0.55, ...o.cfg });
      if (o.riscos) riscosVelocidade(c, infoBrutus.maos[o.riscos.mao], o.riscos);
    },
  });
}
// riscos brancos de velocidade atrás do punho (dentro do recorte: acompanham o personagem)
function riscosVelocidade(c, [mx, my], { dx = 1, dy = 0, a = 1, comp = 420, n = 5 }) {
  if (a <= 0) return;
  const r = rnd(5);
  c.save(); c.fillStyle = '#ffffff';
  const L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L, nx = -uy, ny = ux;
  for (let i = 0; i < n; i++) {
    const off = (i - (n - 1) / 2) * 34 + (r() - 0.5) * 14, l = comp * (0.55 + r() * 0.45) * a, w = 7 + r() * 5;
    const x0 = mx + nx * off + ux * 50, y0 = my + ny * off + uy * 50;
    c.beginPath(); c.moveTo(x0 + nx * w, y0 + ny * w); c.lineTo(x0 + ux * l, y0 + uy * l); c.lineTo(x0 - nx * w, y0 - ny * w); c.closePath(); c.fill();
  }
  c.restore();
}

// ---------------- torcida ----------------
let humorAtual = '';
function torcida(t, humor = 'festa', o = {}) {
  if (humor !== humorAtual) { humorAtual = humor; for (const p of plateia) p.rc.desenhado = false; }
  for (const p of plateia) {
    const pula = humor === 'festa' ? Math.max(0, Math.sin((t * 2.2 + p.fase) * Math.PI * 2)) * 0.06 : 0;
    p.rc.atualizar({
      x: p.x, y: p.y + pula, z: p.z, cam: P.cam, sol: A.sol, blob: 0, tom: o.tom ?? '#efe0cc',
      desenhar: (c) => desenharP(c, humor === 'festa' ? figurante(p.sem) : figurante(p.sem, { expr: ['surpreso', 'assustado', 'surpreso', 'serio'][p.sem % 4], bracos: ['solto', 'cabeca', 'solto', 'aplaude'][p.sem % 4], boca: 0.5 })),
    });
  }
}

// ---------------- grafismos 2D por cima ----------------
function anelImpacto(c, x, y, f, esc = 1) {
  if (f < 0 || f > 1) return;
  c.save(); c.translate(x, y);
  c.globalAlpha = 1 - f;
  c.strokeStyle = '#ffffff'; c.lineWidth = (38 * (1 - f) + 4) * esc;
  c.beginPath(); c.arc(0, 0, (60 + 360 * saida(f)) * esc, 0, 7); c.stroke();
  c.lineWidth = (14 * (1 - f) + 2) * esc; c.beginPath(); c.arc(0, 0, (30 + 220 * saida(f * 1.3)) * esc, 0, 7); c.stroke();
  // espetos
  c.fillStyle = '#fffbe8';
  for (let i = 0; i < 12; i++) {
    const a = (i / 12) * Math.PI * 2 + 0.2, r0 = (90 + 200 * f) * esc, r1 = r0 + (260 * (1 - f) + 40) * esc, w = 0.06 * (1 - f) + 0.01;
    c.beginPath(); c.moveTo(Math.cos(a - w) * r0, Math.sin(a - w) * r0); c.lineTo(Math.cos(a) * r1, Math.sin(a) * r1); c.lineTo(Math.cos(a + w) * r0, Math.sin(a + w) * r0); c.closePath(); c.fill();
  }
  c.restore();
}
function tituloNome(c, tl, nome, sub) {
  const a = clamp(tl / 0.12, 0, 1) * (1 - clamp((tl - 1.25) / 0.2, 0, 1));
  if (a <= 0) return;
  const e = estouro(tl / 0.28);
  c.save(); c.translate(560, 380); c.rotate(-0.07); c.scale(e, e); c.globalAlpha = a;
  c.font = '800 210px RC'; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.lineJoin = 'round';
  c.shadowColor = 'rgba(0,0,0,0.6)'; c.shadowBlur = 30; c.shadowOffsetY = 14;
  c.lineWidth = 34; c.strokeStyle = '#1a0d0a'; c.strokeText(nome, 0, 0);
  c.shadowColor = 'transparent';
  const g = c.createLinearGradient(0, -90, 0, 90); g.addColorStop(0, '#ffe08a'); g.addColorStop(0.55, '#ff9a3c'); g.addColorStop(1, '#d4462a');
  c.fillStyle = g; c.fillText(nome, 0, 0);
  c.lineWidth = 5; c.strokeStyle = 'rgba(255,255,255,0.55)'; c.strokeText(nome, 0, -4);
  // faixa com o apelido
  const s = saida((tl - 0.12) / 0.25);
  if (s > 0) {
    c.font = '800 58px RC'; const w = c.measureText(sub).width + 60;
    c.save(); c.translate(0, 135); c.scale(s, 1);
    c.fillStyle = '#1a0d0a'; c.fillRect(-w / 2 - 6, -42, w + 12, 84);
    c.fillStyle = '#c23a28'; c.fillRect(-w / 2, -36, w, 72);
    c.fillStyle = '#fff3df'; c.fillText(sub, 0, 2);
    c.restore();
  }
  c.restore();
}
function riscosTela(c, x, y, dx, dy, a, n = 6, comp = 300) {
  if (a <= 0) return;
  const r = rnd(11), L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L, nx = -uy, ny = ux;
  c.save(); c.globalAlpha = a; c.fillStyle = '#ffffff';
  for (let i = 0; i < n; i++) {
    const off = (i - (n - 1) / 2) * 26 + (r() - 0.5) * 10, l = comp * (0.5 + r() * 0.5), w = 5 + r() * 4;
    const x0 = x + nx * off + ux * 40, y0 = y + ny * off + uy * 40;
    c.beginPath(); c.moveTo(x0 + nx * w, y0 + ny * w); c.lineTo(x0 + ux * l, y0 + uy * l); c.lineTo(x0 - nx * w, y0 - ny * w); c.closePath(); c.fill();
  }
  c.restore();
}

// ======================================================================
// quadro
// ======================================================================
export function renderFrame(n) {
  const fps = PL.fps, t = n / fps;
  let i = PL.inicio.findIndex((s, k) => t >= s && t < s + PL.planos[k].dur);
  if (i < 0) i = PL.planos.length - 1;
  const pl = PL.planos[i], tl = t - PL.inicio[i], D = pl.dur;
  A.atualizar(t);
  tremor = 0;
  let render = { quadro: n, abertura: 0.0035, foco: 4, maxDesfoque: 0.012, vinheta: 0.6, flash: 0, quente: 1 };
  const depois = []; // grafismos 2D
  const bx = 0.55, gx = -0.5; // posições base dos lutadores

  if (pl.id === 'abertura') {
    // plano alto e aberto descendo sobre a arena: torcida em festa, os dois se encarando
    const u = suave(tl / D);
    camera(t, tl, { pos: [lerp(3.6, 2.4, u), lerp(8.6, 5.6, u), lerp(9.6, 7.4, u)], olha: [0, 0.7, 0], fov: 38, chega: [0, 0, 0] });
    torcida(t, 'festa');
    atualizarBode(gx, 0, { inclinaCam: 0.35, expr: 'tedio', pose: { vira: 0.35 } });
    const bob = Math.sin(t * 7) * 0.5 + 0.5;
    atualizarBrutus(bx, 0, { inclinaCam: 0.35, cfg: { expr: 'convencido', bracos: 'guarda', pernas: { abre: 0.4, dobra: 0.3 + bob * 0.08 } } });
    render = { ...render, abertura: 0 };
  } else if (pl.id === 'brutus') {
    // plano de lado na altura do peito: o Brutus solta o soco, o bode só joga o corpo pra trás
    camera(t, tl, { pos: [lerp(1.2, 1.45, tl / D), 1.15, 4.3], olha: [lerp(-0.1, 0.0, tl / D), 1.08, 0], fov: 38 });
    torcida(t, 'festa');
    const s = clamp((tl - 0.3) / 0.12, 0, 1), volta = clamp((tl - 0.75) / 0.25, 0, 1), soco = suave(s) * (1 - suave(volta));
    const desvia = suave(clamp((tl - 0.32) / 0.14, 0, 1)) * (1 - suave(clamp((tl - 0.8) / 0.3, 0, 1)));
    atualizarBode(gx - desvia * 0.12, 0, { expr: desvia > 0.3 ? 'tedio' : 'tedio', olharX: 1, pose: { vira: 0.35, inclina: -0.32 * desvia, ...GUARDA_BODE, bracoE: { ombro: 0.1, cotovelo: 0.4, mao: 'bolso' }, bracoD: { ombro: 0.1, cotovelo: 0.4, mao: 'bolso' } } });
    atualizarBrutus(bx - soco * 0.1, 0, { cfg: { expr: soco > 0.2 ? 'grita' : 'convencido', bracos: poseB('guarda', 'soco', soco), inclina: -0.12 * soco, pernas: { abre: 0.4, dobra: 0.35 } }, riscos: { mao: 0, dx: 1, dy: 0.05, a: s > 0 && s < 1 ? 1 : clamp(1 - (tl - 0.42) / 0.12, 0, 1) * (tl > 0.3 ? 1 : 0) } });
    render.foco = 4.6;
    depois.push((c) => tituloNome(c, tl - 0.05, 'BRUTUS', 'O MARRETA DA GUILDA'));
  } else if (pl.id === 'esqdir') {
    // plano de cima: esquerda, direita; o bode desvia com o mínimo de esforço; sombras compridas no chão
    const gira = lerp(-0.25, 0.1, tl / D);
    camera(t, tl, { pos: [Math.sin(gira) * 2.3, 6.1, Math.cos(gira) * 2.3], olha: [0, 0.3, 0], fov: 36, chega: [0.2, 0.2, 0] });
    torcida(t, 'festa');
    const g1 = suave(clamp((tl - 0.02) / 0.12, 0, 1)) * (1 - suave(clamp((tl - 0.3) / 0.15, 0, 1)));
    const g2 = suave(clamp((tl - 0.58) / 0.12, 0, 1)) * (1 - suave(clamp((tl - 0.9) / 0.2, 0, 1)));
    const pose = g2 > 0 ? poseB('guarda', [[0.32, -2.5], [1.52, 0.02]], g2) : poseB('guarda', 'soco', g1);
    atualizarBrutus(bx - 0.1 * (g1 + g2), 0, { inclinaCam: 0.85, cfg: { expr: 'grita', bracos: pose, inclina: -0.1 * g1 + 0.1 * g2, pernas: { abre: 0.45, dobra: 0.4 } } });
    const d1 = suave(clamp((tl - 0.04) / 0.12, 0, 1)), d2 = suave(clamp((tl - 0.6) / 0.12, 0, 1));
    atualizarBode(gx - 0.05, lerp(0, 0.28, d1) - lerp(0, 0.5, d2), { inclinaCam: 0.85, expr: 'tedio', olharX: 1, pose: { vira: 0.35, inclina: -0.2 * (g1 + g2) } });
    render = { ...render, abertura: 0.002, foco: 6.4 };
    depois.push((c) => {
      const [x0, y0] = tela(brutus, infoBrutus.maos[g2 > 0 ? 1 : 0][0], infoBrutus.maos[g2 > 0 ? 1 : 0][1]);
      riscosTela(c, x0, y0, g2 > 0 ? 1 : 1, g2 > 0 ? -0.3 : 0.3, Math.max(g1, g2) > 0.15 && Math.max(g1, g2) < 0.98 ? 1 : 0);
    });
  } else if (pl.id === 'raiox') {
    // explicação: o braço do Brutus vira diagrama; a mola no ombro carrega antes de cada soco
    const u = tl / D;
    camera(t, tl, { pos: [lerp(1.35, 1.2, u), 1.5, lerp(3.4, 3.05, u)], olha: [0.3, 1.38, 0], fov: 32, deriva: 0.6 });
    torcida(t, 'festa', { tom: '#7d7a80' });
    const rev = saida(tl / 0.35), mola = Math.max(0, Math.sin(Math.min(1, u * 1.15) * Math.PI * 2.0 - 0.4));
    const sai = clamp((u - 0.72) / 0.1, 0, 1);
    atualizarBrutus(bx, 0, { tom: '#ffffff', cfg: { expr: 'convencido', bracos: poseB([[0.85, 0.9], [0.32, -2.5]], 'soco', suave(sai)), raioX: { braco: 0, t: rev, mola: sai > 0 ? 0 : mola, brilho: 0.6 + mola * 0.4 }, pernas: { abre: 0.4, dobra: 0.35 } } });
    atualizarBode(gx, 0, { tom: '#6a6a72', expr: 'tedio', pose: { vira: 0.35 } });
    render = { ...render, abertura: 0.005, foco: 3.2, maxDesfoque: 0.014, vinheta: 0.85, quente: 0.6 };
    depois.push((c) => {
      // tom azul-petróleo de "modo explicação"
      c.save(); c.globalAlpha = 0.18 * rev; c.fillStyle = '#0b3f49'; c.globalCompositeOperation = 'multiply'; c.fillRect(0, 0, P.largura, P.altura); c.restore();
      const [ox, oy] = tela(brutus, infoBrutus.ombros[0][0], infoBrutus.ombros[0][1]);
      // pulso no ombro
      const f = (u * 2.2) % 1;
      c.save(); c.globalAlpha = (1 - f) * 0.8 * rev; c.strokeStyle = '#ffd84a'; c.lineWidth = 8; c.beginPath(); c.arc(ox, oy, 60 + f * 160, 0, 7); c.stroke(); c.restore();
      if (sai > 0 && sai < 1) { const [mx, my] = tela(brutus, infoBrutus.maos[0][0], infoBrutus.maos[0][1]); riscosTela(c, mx, my, 1, 0.1, 1, 6, 260); }
    });
  } else if (pl.id === 'espera') {
    // close no rosto do bode: olhos seguindo o ombro, entediado... e aperta os olhos
    const u = tl / D;
    camera(t, tl, { pos: [lerp(-0.4, -0.5, u), 1.3, lerp(1.75, 1.55, u)], olha: [-0.66, 1.22, 0], fov: 30, deriva: 0.7 });
    torcida(t, 'festa');
    const foca = suave(clamp((u - 0.55) / 0.2, 0, 1));
    const olhar = Math.sin(tl * 9) * 0.2 * (1 - foca) + 0.75;
    atualizarBode(gx, 0, { expr: foca > 0.5 ? 'determinado' : 'tedio', olharX: olhar, olharY: -0.2, piscar: tl > 0.25 && tl < 0.33 ? 1 : 0, pose: { vira: 0.3 } });
    atualizarBrutus(bx, 0, { cfg: { expr: 'grita', bracos: 'guarda', pernas: { abre: 0.4, dobra: 0.35 } } });
    render = { ...render, abertura: 0.01, foco: 1.7, maxDesfoque: 0.016 };
  } else if (pl.id === 'golpe') {
    // o bode entra e acerta o queixo: anel de impacto, clarão, pausa no impacto e tremida
    const TI = 0.2, hold = tl >= TI && tl < TI + 0.12;
    const te = hold ? TI : tl > TI ? tl - 0.12 : tl; // tempo da ação com pausa
    camera(t, tl, { pos: [0.3, 0.95, 4.3], olha: [0.3, 1.2, 0], fov: 34, rolo: 0.05 });
    const entra = saida(te / 0.18);
    const pos = lerp(gx, gx + 0.55, entra);
    const up = suave(clamp((te - 0.06) / 0.14, 0, 1));
    atualizarBode(pos, 0.2, {
      expr: 'determinado', olharX: 1, olharY: -0.4,
      pose: { vira: 0.4, inclina: 0.18 * entra, bracoE: { ombro: 0.35, cotovelo: 2.3, mao: 'punho' }, bracoD: { ombro: lerp(0.3, 2.15, up), cotovelo: lerp(2.45, -0.75, up), mao: 'punho' }, pernaE: { quadril: 0.32 * entra, joelho: 0.3 }, pernaD: { quadril: -0.12, joelho: 0.1 } },
    });
    const bate = clamp((te - TI) / 0.25, 0, 1);
    atualizarBrutus(bx + bate * 0.2, -0.15, { cfg: { expr: bate > 0 || hold ? 'dor' : 'grita', bracos: bate > 0 || hold ? 'voando' : 'guarda', cabInc: hold || bate > 0 ? 0.35 : 0, inclina: 0.25 * saida(bate) + (hold ? 0.12 : 0), pernas: { abre: 0.4, dobra: 0.35 } } });
    torcida(t, 'festa');
    if (tl >= TI) tremor = Math.exp(-(tl - TI) * 6);
    render = { ...render, foco: 4.3, flash: tl >= TI ? 0.75 * Math.exp(-(tl - TI) * 14) : 0 };
    depois.push((c) => {
      const [cx, cy] = tela(brutus, infoBrutus.cabeca[0], infoBrutus.cabeca[1] + infoBrutus.R * 0.95);
      anelImpacto(c, cx, cy, (tl - TI) / 0.32, 1.1);
      if (tl >= TI) F().faiscas(c, tl - TI, cx, cy, '#fff2c0', 26, 1300, 4);
      if (!hold && up > 0.05 && up < 0.98) { const [mx, my] = tela(bode, 0, -900); riscosTela(c, mx + 60, my, -0.2, 1, 0.9, 5, 240); }
    });
  } else if (pl.id === 'fim') {
    const T2 = 0.8;
    if (tl < T2) {
      // o Brutus voa até a cerca: lascas e poeira
      camera(t, tl, { pos: [lerp(-0.9, -0.6, tl / T2), 0.8, 3.5], olha: [2.6, 0.9, -1.8], fov: 40, rolo: -0.04 });
      torcida(t, 'festa');
      const TC = 0.42, f = clamp(tl / TC, 0, 1);
      const x = lerp(bx + 0.2, 4.15, saida(f)), z = lerp(0, -2.7, saida(f)), y = Math.sin(f * Math.PI) * 0.9 * (1 - f * 0.3) + (tl > TC ? 0.0 : 0);
      const caido = tl > TC;
      atualizarBrutus(x, z, { y: caido ? 0.05 : y, blob: 0.8, gira: caido ? -1.2 : -f * 1.4, cfg: { expr: caido ? 'tonto' : 'dor', bracos: 'voando', cabInc: 0.3, pernas: { abre: 0.3, dobra: 0.1 } } });
      atualizarBode(gx + 0.55, 0, { expr: 'tedio', pose: { vira: 0.4, bracoE: { ombro: 0.35, cotovelo: 2.3, mao: 'punho' }, bracoD: { ombro: 2.15, cotovelo: -0.75, mao: 'punho' } } });
      if (tl >= TC) tremor = Math.exp(-(tl - TC) * 7) * 0.8;
      render = { ...render, abertura: 0.003, foco: 4.0 };
      depois.push((c) => {
        const [px, py] = tela(brutus, 0, -500);
        if (tl < TC) riscosTela(c, px - 80, py, -1, 0.35, 0.8, 7, 380);
        if (tl >= TC) {
          F().detritos(c, tl - TC, px + 60, py, '#8a5a36', 18, 900, 3, 26);
          F().fumaca(c, tl - TC, px, py + 220, '#c9a77a', 10, 140, 5, 110);
          anelImpacto(c, px + 40, py, (tl - TC) / 0.3, 0.8);
        }
      });
    } else {
      // corta pro bode: mãos no bolso, entediado; a torcida em silêncio
      const u = (tl - T2) / (D - T2);
      camera(t, tl - T2, { pos: [lerp(-0.35, -0.45, u), 1.2, lerp(3.0, 2.75, u)], olha: [-0.15, 1.0, 0], fov: 30, chega: [0.1, 0.06, 0] });
      torcida(t, 'silencio');
      atualizarBode(gx + 0.55, 0, { expr: 'tedio', olharX: -0.3, piscar: tl - T2 > 0.4 && tl - T2 < 0.48 ? 1 : 0, pose: { vira: 0.05 } });
      atualizarBrutus(4.15, -2.7, { y: 0.05, gira: -1.2, cfg: { expr: 'tonto', bracos: 'voando', pernas: { abre: 0.3, dobra: 0.1 } } });
      render = { ...render, abertura: 0.0045, foco: 2.9 };
    }
  }

  P.render(render);
  const c = P.fctx;
  for (const f of depois) f(c);
  // legenda (2–4 palavras, palavra-chave em amarelo, ~78% da altura)
  const b = pl.blocos?.find((bl) => tl >= bl.t0 && tl < bl.t1 + (bl === pl.blocos.at(-1) ? 0.6 : 0));
  if (b) U().legenda(c, b.texto, pl.destaque ?? [], 1, 1500, 1.0);
}
