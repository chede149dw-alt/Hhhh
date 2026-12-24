// O Apagador: monstro de lousa quebrada. Crânio e tronco esculpidos, placas de ardósia com borda de giz em fileiras
// alternadas, juba de réguas e lápis, chifres da moldura do quadro, dentes de giz, olhos de espiral e mãos de apagador.
import * as THREE from "three";
import React, { useMemo } from "react";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { canvasTex } from "../bussola/lib/tex";
import { clamp, lerp, rng, V3 } from "../bussola/lib/util";
import { Peca, peca, Pecas } from "../ovo/escamado";
import { tubo } from "../ovo/formas";
import { Escrita, Graos, sorteio } from "./giz";

const v = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
type Rel = { d: V3; a: number; s: number };
// superfície implícita: elipsoide + relevos
class Forma {
  dirs: THREE.Vector3[];
  constructor(public e: V3, public rel: Rel[], public corte?: (p: THREE.Vector3) => void) {
    this.dirs = rel.map((r) => v(...r.d).normalize());
  }
  ponto(d: THREE.Vector3) {
    let r = 1;
    this.rel.forEach((q, i) => (r += q.a * Math.exp(-d.distanceToSquared(this.dirs[i]) / (2 * q.s * q.s))));
    const p = v(d.x * r * this.e[0], d.y * r * this.e[1], d.z * r * this.e[2]);
    this.corte?.(p);
    return p;
  }
  quadro(d: THREE.Vector3, eixo: THREE.Vector3) {
    const p = this.ponto(d);
    const t1 = v(0, 0, 0).crossVectors(d, Math.abs(d.y) < 0.9 ? v(0, 1, 0) : v(1, 0, 0)).normalize();
    const t2 = v(0, 0, 0).crossVectors(d, t1).normalize();
    const e = 0.02;
    const a = this.ponto(d.clone().addScaledVector(t1, e).normalize()).sub(this.ponto(d.clone().addScaledVector(t1, -e).normalize()));
    const b = this.ponto(d.clone().addScaledVector(t2, e).normalize()).sub(this.ponto(d.clone().addScaledVector(t2, -e).normalize()));
    const n = v(0, 0, 0).crossVectors(a, b).normalize();
    if (n.dot(d) < 0) n.negate();
    // sentido "para trás": afastando do polo
    const tr = eixo.clone().negate().addScaledVector(n, eixo.dot(n)).normalize();
    return { p, n, tr };
  }
  malha(cor: (d: THREE.Vector3) => THREE.Color, seg = 72) {
    const g = new THREE.SphereGeometry(1, seg, Math.round(seg * 0.7));
    const P = g.getAttribute("position");
    const c: number[] = [];
    const d = v(0, 0, 0);
    for (let i = 0; i < P.count; i++) {
      d.fromBufferAttribute(P, i).normalize();
      const p = this.ponto(d);
      P.setXYZ(i, p.x, p.y, p.z);
      const k = cor(d);
      c.push(k.r, k.g, k.b);
    }
    g.setAttribute("color", new THREE.Float32BufferAttribute(c, 3));
    g.computeVertexNormals();
    return g;
  }
}
const ARD = ["#1c4a3c", "#245a49", "#143529", "#2f7059", "#1a4034", "#102b23"].map((c) => new THREE.Color(c));
// caco de lousa: polígono irregular e pontudo, face plana com restos de escrita, chanfro branco de giz, bordas vivas
function geoCaco(seed: number, cor: THREE.Color): THREE.BufferGeometry {
  const r = rng(seed * 31 + 7);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  // contorno: base estreita, alarga, termina em ponta fora do centro
  const px = j(0.22);
  const cont: [number, number][] = [
    [-0.26 + j(0.06), 0],
    [-0.52 + j(0.07), 0.3 + j(0.09)],
    [-0.4 + j(0.1), 0.7 + j(0.08)],
    [px, 1.04 + j(0.06)],
    [0.42 + j(0.1), 0.62 + j(0.1)],
    [0.5 + j(0.08), 0.24 + j(0.09)],
    [0.24 + j(0.06), 0],
  ];
  const cx = 0,
    cy = 0.46;
  const pos: number[] = [],
    col: number[] = [],
    uv: number[] = [];
  const branco = new THREE.Color("#eef7f3");
  const tri = (a: number[], b: number[], c: number[], ca: THREE.Color, cb: THREE.Color, cc: THREE.Color, face: boolean) => {
    pos.push(...a, ...b, ...c);
    for (const k of [ca, cb, cc]) col.push(k.r, k.g, k.b);
    for (const q of [a, b, c]) uv.push(face ? 0.5 + q[0] * 0.45 + (seed % 3) * 0.33 : 0.01, face ? q[1] * 0.45 + (seed % 2) * 0.5 : 0.01);
  };
  const topo = cont.map(([x, y], i) => [cx + (x - cx) * 0.84, cy + (y - cy) * 0.86, 0.15 + (i % 2) * 0.02]);
  const anel = cont.map(([x, y]) => [x, y, 0.07]);
  const saia = cont.map(([x, y]) => [x * 0.96, cy + (y - cy) * 0.96, -0.07]);
  const centro = [cx + j(0.08), cy + j(0.1), 0.2];
  const n = cont.length;
  for (let i = 0; i < n; i++) {
    const k = (i + 1) % n;
    const t = cor.clone().multiplyScalar(0.8 + r() * 0.5);
    const esc = i === n - 1 || i === 0 || i === n - 2 ? 0.55 : 1;
    const b = branco.clone().multiplyScalar(esc * (0.75 + r() * 0.3));
    // sentido anti-horário visto de +z: contorno está em sentido horário (sobe pela esquerda)
    tri(centro, topo[k], topo[i], t, t.clone().multiplyScalar(esc), t.clone().multiplyScalar(esc), true);
    tri(topo[i], topo[k], anel[k], b, b, b, false);
    tri(topo[i], anel[k], anel[i], b, b, b, false);
    const e = cor.clone().multiplyScalar(0.5);
    tri(anel[i], anel[k], saia[k], e, e, e, false);
    tri(anel[i], saia[k], saia[i], e, e, e, false);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3));
  g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2));
  g.computeVertexNormals();
  return g;
}
const restosTex = () =>
  canvasTex(
    "restos-giz",
    512,
    512,
    (ctx, w, h) => {
      ctx.fillStyle = "#a8a8a8";
      ctx.fillRect(0, 0, w, h);
      const r = rng(77);
      for (let i = 0; i < 60; i++) {
        ctx.save();
        ctx.translate(r() * w, r() * h);
        ctx.rotate(r() * 3);
        ctx.fillStyle = `rgba(255,255,255,${0.05 + r() * 0.14})`;
        ctx.fillRect(-60, -9, 120, 18);
        ctx.restore();
      }
      ctx.font = "60px Giz";
      ["Lia", "2+2", "Ana", "x = 7", "abc", "Rui", "9/4", "Zeca", "???", "1986"].forEach((t, i) => {
        ctx.save();
        ctx.translate(30 + (i % 3) * 165 + r() * 20, 80 + Math.floor(i / 3) * 125);
        ctx.rotate((r() - 0.5) * 0.7);
        ctx.fillStyle = "rgba(255,255,255,0.85)";
        ctx.fillText(t, 0, 0);
        ctx.restore();
      });
      for (let i = 0; i < 500; i++) {
        ctx.fillStyle = `rgba(255,255,255,${r() * 0.6})`;
        ctx.fillRect(r() * w, r() * h, 1 + r() * 3, 1 + r() * 2);
      }
      ctx.fillStyle = "#ffffff";
      ctx.fillRect(0, h - 14, 14, 14);
    },
    { repeat: [1, 1] }
  );
// fileiras de placas em volta de um polo
type Cacos6 = Peca[][]; // uma lista por formato de caco
function placas(f: Forma, polo: THREE.Vector3, o: { a0: number; a1: number; tam: (d: THREE.Vector3) => number; pula?: (d: THREE.Vector3, p: THREE.Vector3) => boolean; seed: number; levanta?: number }): Cacos6 {
  const out: Cacos6 = [[], [], [], [], [], []];
  const r = rng(o.seed);
  const u1 = v(0, 0, 0).crossVectors(polo, Math.abs(polo.y) < 0.9 ? v(0, 1, 0) : v(1, 0, 0)).normalize();
  const u2 = v(0, 0, 0).crossVectors(polo, u1);
  let a = o.a0,
    fila = 0;
  while (a < o.a1) {
    const dir = (b: number) => polo.clone().multiplyScalar(Math.cos(a)).addScaledVector(u1, Math.sin(a) * Math.cos(b)).addScaledVector(u2, Math.sin(a) * Math.sin(b));
    let per = 0;
    let ant = f.ponto(dir(0));
    for (let i = 1; i <= 48; i++) {
      const q = f.ponto(dir((i / 48) * Math.PI * 2));
      per += q.distanceTo(ant);
      ant = q;
    }
    const tm = o.tam(dir(0.8));
    const n = Math.max(5, Math.round(per / (tm * 0.9)));
    for (let i = 0; i < n; i++) {
      const d = dir(((i + (fila % 2) * 0.5) / n) * Math.PI * 2);
      const q = f.quadro(d, polo);
      const kk = r(),
        gg = r(),
        hh = r();
      if (o.pula?.(d, q.p)) continue;
      const t = o.tam(d) * (0.82 + gg * 0.5);
      const lev = (o.levanta ?? 0.24) + (hh - 0.5) * 0.16;
      const dr = q.tr.clone().multiplyScalar(Math.cos(lev)).addScaledVector(q.n, Math.sin(lev));
      dr.applyAxisAngle(q.n, (kk - 0.5) * 0.9);
      out[Math.floor((kk * 37.7) % 1 * 6)].push(peca(q.p.clone().addScaledVector(q.n, -t * 0.02).addScaledVector(q.tr, -t * 0.42), dr, q.n, t * 1.12, t * 1.45, t * 1.2, new THREE.Color(1, 1, 1).multiplyScalar(0.85 + gg * 0.3)));
    }
    a += (tm * 0.8) / ((f.e[0] + f.e[1] + f.e[2]) / 3);
    fila++;
  }
  return out;
}

// ---------- formas ----------
const CAB = new Forma(
  [0.74, 0.56, 0.7],
  [
    { d: [0.46, 0.46, 0.78], a: 0.2, s: 0.2 },
    { d: [-0.46, 0.46, 0.78], a: 0.2, s: 0.2 },
    { d: [0.42, 0.13, 0.9], a: -0.24, s: 0.17 },
    { d: [-0.42, 0.13, 0.9], a: -0.24, s: 0.17 },
    { d: [0, -0.12, 1], a: 0.26, s: 0.26 },
    { d: [0, 0.12, 1], a: 0.1, s: 0.13 },
    { d: [0.85, -0.12, 0.55], a: 0.16, s: 0.22 },
    { d: [-0.85, -0.12, 0.55], a: 0.16, s: 0.22 },
    { d: [0, 0.9, 0.3], a: 0.1, s: 0.3 },
    { d: [0.12, 0.02, 1], a: -0.07, s: 0.05 },
    { d: [-0.12, 0.02, 1], a: -0.07, s: 0.05 },
  ],
  (p) => {
    if (p.y < -0.16) p.y = -0.16 + (p.y + 0.16) * 0.12;
  }
);
const JAW = new Forma(
  [0.7, 0.42, 0.72],
  [
    { d: [0, -0.4, 1], a: 0.16, s: 0.24 },
    { d: [0.8, -0.3, 0.4], a: 0.1, s: 0.25 },
    { d: [-0.8, -0.3, 0.4], a: 0.1, s: 0.25 },
  ],
  (p) => {
    if (p.y > -0.02) p.y = -0.02 + (p.y + 0.02) * 0.1;
  }
);
const TRONCO = new Forma(
  [0.92, 0.98, 0.6],
  [
    { d: [0.62, 0.5, 0.6], a: 0.16, s: 0.34 },
    { d: [-0.62, 0.5, 0.6], a: 0.16, s: 0.34 },
    { d: [0.95, 0.6, 0], a: 0.22, s: 0.4 },
    { d: [-0.95, 0.6, 0], a: 0.22, s: 0.4 },
    { d: [0, 0.55, -0.8], a: 0.24, s: 0.45 },
    { d: [0, -0.6, 0.7], a: -0.12, s: 0.35 },
    { d: [0.8, -0.55, 0], a: -0.24, s: 0.4 },
    { d: [-0.8, -0.55, 0], a: -0.24, s: 0.4 },
  ]
);
const OMBRO = new Forma([0.42, 0.4, 0.42], []);
const SEG_A = new Forma([0.25, 0.56, 0.25], []);
const SEG_B = new Forma([0.27, 0.6, 0.27], [{ d: [0, 0.5, 0], a: 0.05, s: 0.3 }]);

const caixa = (w: number, h: number, d: number, p: V3, r = 0.02) => {
  const g = new RoundedBoxGeometry(w, h, d, 2, r);
  g.translate(...p);
  return g;
};
const pintaG = (g: THREE.BufferGeometry, cor: (x: number, y: number, z: number) => THREE.Color) => {
  const P = g.getAttribute("position");
  const c: number[] = [];
  for (let i = 0; i < P.count; i++) {
    const k = cor(P.getX(i), P.getY(i), P.getZ(i));
    c.push(k.r, k.g, k.b);
  }
  g.setAttribute("color", new THREE.Float32BufferAttribute(c, 3));
  return g;
};
const junta = (l: THREE.BufferGeometry[]) => mergeGeometries(l.map((g) => (g.index ? g.toNonIndexed() : g)))!;
const C = (h: string) => new THREE.Color(h);

function constroi() {
  const pele = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.8, emissive: C("#1fae83"), emissiveIntensity: 0.3 });
  const placa = new THREE.MeshStandardMaterial({ vertexColors: true, map: restosTex(), roughness: 0.62, side: THREE.DoubleSide, flatShading: true });
  const osso = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.7 });
  const cacos = ARD.map((c, i) => geoCaco(i + 1, c.clone().multiplyScalar(1.5)));
  const escuro = () => C("#0b2019");
  const olhoOc = (d: THREE.Vector3) => Math.exp(-((Math.abs(d.x) - 0.42) ** 2 + (d.y - 0.13) ** 2 + (d.z - 0.9) ** 2) / 0.05);
  const cab = {
    malha: CAB.malha((d) => C("#143a2f").multiplyScalar(1 - 0.85 * olhoOc(d))),
    placas: placas(CAB, v(0, -0.08, 1).normalize(), {
      a0: 0.05,
      a1: 2.9,
      seed: 3,
      levanta: 0.26,
      tam: (d) => 0.1 + 0.11 * clamp((0.9 - d.z) / 1.3) + (d.y > 0.3 && d.z > 0.4 ? 0.04 : 0),
      pula: (d, p) => p.y < -0.13 || olhoOc(d) > 0.2,
    }),
  };
  const jaw = {
    malha: JAW.malha((d) => (d.y > -0.25 ? C("#06120f") : C("#143a2f"))),
    placas: placas(JAW, v(0, -0.25, 1).normalize(), { a0: 0.12, a1: 2.4, seed: 7, tam: (d) => 0.1 + 0.08 * clamp((0.8 - d.z) / 1.2), pula: (d, p) => p.y > -0.05 }),
  };
  const tr = { malha: TRONCO.malha(escuro), placas: placas(TRONCO, v(0, 1, 0.12).normalize(), { a0: 0.35, a1: 2.75, seed: 11, tam: (d) => 0.23 + 0.06 * Math.max(0, d.z), levanta: 0.2 }) };
  const om = { malha: OMBRO.malha(escuro, 32), placas: placas(OMBRO, v(0, 1, 0), { a0: 0.05, a1: 2.4, seed: 13, tam: () => 0.2, levanta: 0.4 }) };
  const sa = { malha: SEG_A.malha(escuro, 32), placas: placas(SEG_A, v(0, 1, 0), { a0: 0.3, a1: 2.9, seed: 17, tam: () => 0.16, levanta: 0.32 }) };
  const sb = { malha: SEG_B.malha(escuro, 32), placas: placas(SEG_B, v(0, 1, 0), { a0: 0.3, a1: 2.9, seed: 19, tam: () => 0.155, levanta: 0.34 }) };
  // dentes de giz em arco
  const dentes = (cima: boolean) => {
    const l: THREE.BufferGeometry[] = [];
    const n = cima ? 17 : 15;
    const cores = ["#ffffff", "#f3f7f9", "#ffffff", "#ffe98a", "#ffffff", "#ffb8d6", "#f3f7f9", "#a8e4ff"];
    for (let fila = 0; fila < 2; fila++)
      for (let i = 0; i < n; i++) {
        const u = (i + (fila ? 0.5 : 0)) / (n - 1) - 0.5;
        if (Math.abs(u) > 0.5) continue;
        const a = u * 2.7;
        const rx = (cima ? 0.62 : 0.57) - fila * 0.09,
          rz = (cima ? 0.76 : 0.72) - fila * 0.09;
        const len = (0.15 + 0.13 * Math.abs(Math.sin(i * 2.3 + (cima ? 0 : 1)))) * (1 - Math.abs(u) * 0.7) * (fila ? 0.75 : 1);
        const afiado = (i * 7 + fila * 3 + (cima ? 0 : 2)) % 5 < 3;
        const corpo = new THREE.CylinderGeometry(0.031, 0.029, len, 9, 1);
        corpo.translate(0, -len / 2, 0);
        const pt = new THREE.CylinderGeometry(0.029, afiado ? 0.004 : 0.024, afiado ? 0.1 : 0.012, 9, 1);
        pt.translate(0, -len - (afiado ? 0.05 : 0.006), 0);
        const g = junta([corpo, pt]);
        if (!cima) g.rotateX(Math.PI);
        g.rotateZ(Math.sin(i * 4.7) * 0.16);
        g.rotateX(cima ? -0.12 : 0.12);
        g.translate(Math.sin(a) * rx, cima ? -0.13 : -0.05, Math.cos(a) * rz - 0.02);
        const c = C(cores[(i * 3 + fila) % 8]);
        l.push(pintaG(g, () => c));
      }
    return junta(l);
  };
  // chifres: moldura de madeira torcida, com lascas claras na ponta
  const chifre = tubo(
    [
      [0, 0, 0],
      [0.22, 0.26, -0.1],
      [0.5, 0.42, -0.12],
      [0.74, 0.36, 0.08],
      [0.86, 0.2, 0.3],
    ],
    (u) => 0.135 * Math.pow(1 - u, 0.75) + 0.012 + 0.012 * Math.max(0, Math.sin(u * 70)),
    "chifre-moldura",
    90,
    12
  ).clone();
  {
    const P = chifre.getAttribute("position");
    const c: number[] = [];
    for (let i = 0; i < P.count; i++) {
      const u = Math.floor(i / 13) / 90;
      const k = C("#7a4a24").lerp(C("#f0d8a8"), clamp((u - 0.55) / 0.45)).multiplyScalar(0.7 + 0.45 * Math.max(0, Math.sin(u * 70)));
      c.push(k.r, k.g, k.b);
    }
    chifre.setAttribute("color", new THREE.Float32BufferAttribute(c, 3));
  }
  // lápis e réguas da juba
  const lapis = (cor: string) => {
    const corpo = new THREE.CylinderGeometry(0.03, 0.03, 0.8, 6);
    corpo.translate(0, 0.4, 0);
    const mad = new THREE.CylinderGeometry(0.009, 0.03, 0.1, 6);
    mad.translate(0, 0.85, 0);
    const pt = new THREE.ConeGeometry(0.009, 0.03, 6);
    pt.translate(0, 0.915, 0);
    return junta([pintaG(corpo, (x) => C(cor).multiplyScalar(x > 0.01 ? 1.1 : 0.85)), pintaG(mad, () => C("#efcf98")), pintaG(pt, () => C(cor).multiplyScalar(0.5))]);
  };
  const regua = () => {
    const g = new THREE.BoxGeometry(0.1, 1, 0.014, 1, 40, 1);
    g.translate(0, 0.5, 0);
    return pintaG(g, (x, y) => (x > 0.02 && Math.round(y * 40) % 2 === 0 ? C("#5a3a14") : C("#e2a83a").multiplyScalar(0.85 + 0.2 * Math.sin(y * 30))));
  };
  const G = [lapis("#e8433a"), lapis("#2f8fd0"), lapis("#f2b01e"), lapis("#3fae6a"), regua().toNonIndexed()];
  const juba: Peca[][] = G.map(() => []);
  const r = rng(23);
  for (let fila = 0; fila < 3; fila++) {
    const n = 15 + fila * 2;
    for (let i = 0; i < n; i++) {
      const a = lerp(-0.42, Math.PI + 0.42, i / (n - 1)) + (r() - 0.5) * 0.08; // do lado direito ao esquerdo por cima
      const d = v(Math.cos(a), Math.sin(a) * 0.95, -0.12 - fila * 0.42).normalize();
      const p = CAB.ponto(d).multiplyScalar(0.92);
      const dir = v(Math.cos(a), Math.sin(a) + 0.12, -0.35 - fila * 0.55).normalize();
      const k = Math.floor(r() * 5);
      const L = (0.62 + r() * 0.34) * (1 + 0.18 * Math.sin(Math.max(0, a))) * (k === 4 ? 0.92 : 1);
      juba[k].push(peca(p, dir, v(0, 0.2, 1), 1.25, L, 1.25, C("#ffffff").multiplyScalar(0.8 + r() * 0.3)));
    }
  }
  // mão: madeira por fora, feltro listrado na palma
  const madeira = junta([pintaG(caixa(0.66, 0.5, 0.13, [0, -0.25, -0.07], 0.035), (x, y) => C("#b07a3e").multiplyScalar(0.8 + 0.25 * Math.sin(x * 60 + y * 8)))]);
  const feltro = junta(Array.from({ length: 8 }, (_, i) => pintaG(caixa(0.074, 0.48, 0.13 + (i % 2) * 0.02, [-0.27 + i * 0.077, -0.25, 0.06], 0.02), () => C(["#59636d", "#2b3138", "#8b959e", "#3a424a"][i % 4]))));
  const falange = (w: number, l: number) => {
    const partes: THREE.BufferGeometry[] = [];
    const osso1 = new THREE.CylinderGeometry(w * 1.05, w * 0.72, l * 1.08, 6, 1);
    osso1.translate(0, -l / 2, 0);
    partes.push(pintaG(osso1.toNonIndexed(), (x) => C("#1f4c3e").multiplyScalar(0.75 + (x > 0 ? 0.35 : 0))));
    // anéis de giz e lascas nas juntas
    const anel = new THREE.CylinderGeometry(w * 1.3, w * 1.2, l * 0.2, 6, 1);
    partes.push(pintaG(anel.toNonIndexed(), () => C("#dbeae4")));
    for (const z of [-1, 1]) {
      const lasca = new THREE.ConeGeometry(w * 0.55, l * 0.7, 4);
      lasca.rotateX(z * -0.7);
      lasca.translate(0, -l * 0.18, z * w * 1.15);
      partes.push(pintaG(lasca.toNonIndexed(), (x, y) => (y > 0 ? C("#e6f2ee") : C("#2a6450"))));
    }
    return junta(partes);
  };
  const garra = new THREE.ConeGeometry(0.05, 0.3, 9);
  garra.rotateX(Math.PI);
  garra.translate(0, -0.13, 0);
  pintaG(garra, (x, y) => C("#ffffff").multiplyScalar(0.85 + 0.15 * Math.sin(y * 90)));
  // tábua lascada da moldura
  const tabua = (() => {
    const c = caixa(0.13, 0.62, 0.05, [0, 0.31, 0], 0.01);
    const l1 = new THREE.ConeGeometry(0.045, 0.24, 4);
    l1.translate(-0.035, 0.7, 0);
    const l2 = new THREE.ConeGeometry(0.035, 0.15, 4);
    l2.translate(0.035, 0.67, 0);
    return junta([c, l1, l2].map((g) => pintaG(g, (x, y) => C(y > 0.6 ? "#f0d8a8" : "#8a5a30").multiplyScalar(0.8 + 0.2 * Math.sin(x * 90 + y * 6)))));
  })();
  return { pele, placa, osso, cacos, cab, jaw, tr, om, sa, sb, dc: dentes(true), db: dentes(false), chifre, G, juba, madeira, feltro, f1: falange(0.07, 0.21), f2: falange(0.058, 0.17), garra, tabua };
}
let _k: ReturnType<typeof constroi> | null = null;
const K = () => (_k ??= constroi());

const espiral = () =>
  canvasTex("olho-espiral", 256, 256, (ctx, w) => {
    ctx.fillStyle = "#04120e";
    ctx.fillRect(0, 0, w, w);
    ctx.strokeStyle = "#ffffff";
    ctx.lineCap = "round";
    const r = rng(2);
    for (let p = 0; p < 3; p++) {
      ctx.globalAlpha = p ? 0.5 : 1;
      ctx.lineWidth = p ? 5 : 15;
      ctx.beginPath();
      for (let i = 0; i < 260; i++) {
        const a = i * 0.092,
          q = 4 + i * 0.46;
        const x = w / 2 + Math.cos(a) * q + (r() - 0.5) * 4,
          y = w / 2 + Math.sin(a) * q + (r() - 0.5) * 4;
        i ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
      }
      ctx.stroke();
    }
  });

const Dedo: React.FC<{ x: number; dobra: number; esc?: number; ang?: number }> = ({ x, dobra, esc = 1, ang = 0 }) => {
  const k = K();
  return (
    <group position={[x, -0.48, 0]} rotation={[-dobra * 0.55, 0, ang]} scale={esc}>
      <mesh geometry={k.f1} material={k.osso} castShadow />
      <group position={[0, -0.24, 0]} rotation={[-dobra * 0.95, 0, 0]}>
        <mesh geometry={k.f2} material={k.osso} castShadow />
        <group position={[0, -0.2, 0]} rotation={[-dobra * 0.7, 0, 0]}>
          <mesh geometry={k.garra} material={k.osso} castShadow />
        </group>
      </group>
    </group>
  );
};
// palma (feltro) virada para +z local; dedos para -y
export const MaoApagador: React.FC<{ dobra?: number; esc?: number; lado?: 1 | -1; suja?: number }> = ({ dobra = 0.4, esc = 1, lado = 1, suja = 0 }) => {
  const k = K();
  return (
    <group scale={esc}>
      <mesh geometry={k.madeira} material={k.osso} castShadow receiveShadow />
      <mesh geometry={k.feltro} material={k.osso} castShadow receiveShadow />
      {suja > 0 && (
        <mesh position={[0, -0.25, 0.14]}>
          <planeGeometry args={[0.6, 0.46]} />
          <meshBasicMaterial color="#eaf4f2" transparent opacity={0.35 * suja} depthWrite={false} />
        </mesh>
      )}
      {[-0.25, -0.085, 0.085, 0.25].map((x, i) => (
        <Dedo key={i} x={x} dobra={-dobra * (0.9 + i * 0.07)} ang={x * 0.45} esc={i === 1 || i === 2 ? 1.12 : 0.98} />
      ))}
      <group position={[-lado * 0.32, -0.02, 0.02]} rotation={[0, 0, -lado * 0.95]}>
        <group position={[0, 0.4, 0]}>
          <Dedo x={0} dobra={-dobra * 0.8} esc={0.95} />
        </group>
      </group>
    </group>
  );
};

const CacosM: React.FC<{ l: Cacos6 }> = ({ l }) => {
  const k = K();
  return (
    <>
      {l.map((x, i) => (x.length ? <Pecas key={i} g={k.cacos[i]} m={k.placa} lista={x} /> : null))}
    </>
  );
};
const L1 = 0.95,
  L2 = 1.05;
const Segmento: React.FC<{ a: THREE.Vector3; b: THREE.Vector3; m: { malha: THREE.BufferGeometry; placas: Cacos6 }; base: number }> = ({ a, b, m, base }) => {
  const k = K();
  const d = b.clone().sub(a);
  const L = d.length();
  const q = new THREE.Quaternion().setFromUnitVectors(v(0, -1, 0), d.clone().normalize());
  const mid = a.clone().add(b).multiplyScalar(0.5);
  const e = L / base;
  return (
    <group position={mid} quaternion={q} scale={[1 / Math.pow(e, 0.35), e, 1 / Math.pow(e, 0.35)]}>
      <mesh geometry={m.malha} material={k.pele} castShadow />
      <CacosM l={m.placas} />
    </group>
  );
};
export type ApagadorP = {
  t: number;
  maoE?: V3; // no espaço do monstro (frente = +z). E = -x
  maoD?: V3;
  rotE?: V3; // orientação da mão (padrão: segue o antebraço)
  rotD?: V3;
  dobraE?: number;
  dobraD?: number;
  boca?: number;
  olha?: [number, number]; // giro da cabeça (y, x)
  tomba?: number; // cabeça para o lado
  incha?: number; // 0..1
  nomes?: number; // 0..1 nomes coloridos brilhando no corpo
  olhos?: number; // brilho
  corpoY?: number; // sobe/desce o tronco inteiro
  semPo?: boolean;
  sujaE?: number;
  sujaD?: number;
};
const NOMES: [string, string][] = [
  ["Duda", "#ff8ac0"],
  ["Rafa", "#7fd8ff"],
  ["Malu", "#c9a0ff"],
  ["Nina", "#ffe15a"],
  ["Caio Luz", "#ffffff"],
  ["Juca", "#9dff9a"],
  ["Sol", "#ffb05a"],
  ["Davi", "#7fd8ff"],
  ["Lia", "#9dff9a"],
  ["Beto", "#ff8ac0"],
  ["Igor", "#ffe15a"],
  ["Bia", "#c9a0ff"],
];
export const Apagador: React.FC<ApagadorP> = ({ t, maoE = [-1.25, 0.9, 0.9], maoD = [1.25, 0.9, 0.9], rotE, rotD, dobraE = 0.5, dobraD = 0.5, boca = 0.2, olha = [0, 0], tomba = 0, incha = 0, nomes = 0, olhos = 1, corpoY = 0, semPo, sujaE = 0, sujaD = 0 }) => {
  const k = K();
  const resp = Math.sin(t * 1.9) * 0.012;
  const B = 1 + incha * 0.55;
  const ey = 1.12 + corpoY;
  const ombro = (s: number) => v(s * 0.98 * B, ey + 0.62 + resp * 2, 0.02);
  const braco = (s: 1 | -1, alvo: V3) => {
    const S = ombro(s),
      H = v(...alvo);
    const d = H.clone().sub(S);
    const D = d.length();
    const e = Math.max(1, D / ((L1 + L2) * 0.97));
    const l1 = L1 * e,
      l2 = L2 * e;
    const a = Math.acos(clamp((l1 * l1 + D * D - l2 * l2) / (2 * l1 * D), -1, 1));
    const u = d.clone().normalize();
    const polo = v(s * 1, 0.55, -0.35);
    const w = polo.addScaledVector(u, -polo.dot(u)).normalize();
    const E = S.clone().addScaledVector(u, Math.cos(a) * l1).addScaledVector(w, Math.sin(a) * l1);
    return { S, E, H };
  };
  const bE = braco(-1, maoE),
    bD = braco(1, maoD);
  const mao = (b: { E: THREE.Vector3; H: THREE.Vector3 }, rot: V3 | undefined, dobra: number, lado: 1 | -1, suja: number) => {
    const q = rot ? new THREE.Quaternion().setFromEuler(new THREE.Euler(...rot)) : new THREE.Quaternion().setFromUnitVectors(v(0, -1, 0), b.H.clone().sub(b.E).normalize());
    return (
      <group position={b.H} quaternion={q}>
        <MaoApagador dobra={dobra} lado={lado} esc={1.15} suja={suja} />
      </group>
    );
  };
  const po = sorteio(150, 91);
  const lascas = useMemo<Cacos6>(() => {
    const r = rng(37);
    const l = Array.from({ length: 72 }, (_, i) => {
      const y = r();
      const a = r() * 6.28;
      const rr = (0.25 + y * 0.75) * (0.9 + r() * 0.25);
      const n = v(Math.cos(a), 0.1, Math.sin(a) * 0.72);
      return peca(v(Math.cos(a) * rr, -0.95 + y * 0.95, Math.sin(a) * rr * 0.66), v(-Math.sin(a), 0.7, Math.cos(a)), n, 0.16 + r() * 0.12, 0.2 + r() * 0.16, 0.2, new THREE.Color(1, 1, 1));
    });
    return [0, 1, 2, 3, 4, 5].map((k) => l.filter((_, i) => i % 6 === k));
  }, []);
  const giro = -olha[0];
  void giro;
  return (
    <group>
      {/* tronco */}
      <group position={[0, ey + resp, 0]} scale={[B, 1 + incha * 0.25, 1 + incha * 0.9]}>
        <mesh geometry={k.tr.malha} material={k.pele} castShadow receiveShadow />
        <CacosM l={k.tr.placas} />
        {/* redemoinho de lascas no lugar das pernas */}
        <group position={[0, -0.35, 0]} rotation={[0, t * 0.9, 0]}>
          <CacosM l={lascas} />
        </group>
        {NOMES.map(([n, c], i) => {
            const a = -1.15 + ((i * 0.618) % 1) * 2.3,
              y = -0.55 + (i / 11) * 1.15;
            const d = v(Math.sin(a) * Math.sqrt(1 - y * y * 0.8), y, Math.cos(a) * Math.sqrt(1 - y * y * 0.8)).normalize();
            const q = TRONCO.quadro(d, v(0, 1, 0));
            const p = q.p.clone().addScaledVector(q.n, 0.16);
            return <Escrita key={n} texto={n} alt={0.34} p={[p.x, p.y, p.z]} r={[-Math.asin(clamp(q.n.y, -1, 1)) * 0.6, Math.atan2(q.n.x, q.n.z), Math.sin(i * 3) * 0.2]} u={1} op={nomes > 0 ? clamp(0.25 + nomes * 3 - i * 0.12, 0.25, 1) : 0.25} cor={nomes > 0 ? c : "#ffffff"} brilho={nomes > 0 ? 1 + nomes * 1.6 : 0.8} />;
          })}
      </group>
      {/* braços */}
      {([bE, bD] as const).map((b, i) => (
        <group key={i}>
          <group position={b.S} rotation={[0, 0, i ? -0.5 : 0.5]} scale={1 + incha * 0.3}>
            <mesh geometry={k.om.malha} material={k.pele} castShadow />
            <CacosM l={k.om.placas} />
            {[0, 1, 2].map((q) => (
              <mesh key={q} geometry={k.tabua} material={k.osso} position={[(i ? 1 : -1) * (0.1 + q * 0.12), 0.26 - q * 0.06, -0.12 + q * 0.14]} rotation={[0.3 - q * 0.5, q * 0.4, (i ? -1 : 1) * (0.5 + q * 0.33)]} scale={[1, 0.8 + q * 0.12, 1]} castShadow />
            ))}
          </group>
          <Segmento a={b.S} b={b.E} m={k.sa} base={0.98} />
          <Segmento a={b.E} b={b.H} m={k.sb} base={1.05} />
        </group>
      ))}
      {mao(bE, rotE, dobraE, -1, sujaE)}
      {mao(bD, rotD, dobraD, 1, sujaD)}
      {/* cabeça */}
      <group position={[0, ey + 0.98 + resp * 2 + incha * 0.12, 0.5 + incha * 0.25]} rotation={[olha[1], olha[0], tomba]} scale={1 + incha * 0.16}>
        <mesh geometry={k.cab.malha} material={k.pele} castShadow receiveShadow />
        <CacosM l={k.cab.placas} />
        <mesh geometry={k.dc} material={k.osso} castShadow />
        {[-1, 1].map((s) => (
          <group key={s} position={[s * 0.4, 0.42, 0.02]} scale={[s * 1.15, 1.15, 1.15]} rotation={[0, 0, 0]}>
            <mesh geometry={k.chifre} castShadow>
              <meshStandardMaterial vertexColors roughness={0.7} side={THREE.DoubleSide} />
            </mesh>
          </group>
        ))}
        {k.G.map((g, i) => (
          <Pecas key={i} g={g} m={k.osso} lista={k.juba[i]} />
        ))}
        {[-1, 1].map((s) => (
          <group key={`o${s}`} position={[s * 0.285, 0.1, 0.56]} rotation={[0, s * 0.24, 0]} scale={1.35}>
            <mesh rotation={[0, 0, t * 2.6 * s]}>
              <sphereGeometry args={[0.135, 24, 18]} />
              <meshBasicMaterial color="#04120e" />
            </mesh>
            <mesh position={[0, 0, 0.137]} rotation={[0, 0, t * 2.6 * s]}>
              <circleGeometry args={[0.112, 32]} />
              <meshBasicMaterial map={espiral()} color={new THREE.Color("#d8fff0").multiplyScalar(0.5 + olhos * 1.3)} toneMapped={false} />
            </mesh>
            {/* pálpebra pesada (raiva) */}
            <mesh rotation={[0.3, 0, s * -0.42]} scale={[1.08, 1.02, 1.1]} castShadow>
              <sphereGeometry args={[0.142, 24, 10, 0, Math.PI * 2, 0, 1.12]} />
              <meshStandardMaterial color="#0a1d17" roughness={0.8} side={THREE.DoubleSide} />
            </mesh>
          </group>
        ))}
        {[-1, 1].map((s) => (
          <group key={`s${s}`} position={[s * 0.3, 0.215, 0.73]} rotation={[0.25, s * 0.24, s * 0.46]}>
            {/* sobrancelha: dois cacos compridos que caem para o centro, cortando o topo do olho */}
            <mesh geometry={k.cacos[s > 0 ? 1 : 4]} material={k.placa} position={[-s * 0.2, 0.0, 0.03]} rotation={[0, 0, -s * 1.57]} scale={[0.2, 0.34, 0.26]} castShadow />
            <mesh geometry={k.cacos[s > 0 ? 3 : 0]} material={k.placa} position={[s * 0.02, 0.035, -0.02]} rotation={[0, 0, -s * 1.45]} scale={[0.2, 0.3, 0.26]} castShadow />
          </group>
        ))}
        {/* céu da boca, língua de feltro e mandíbula */}
        <mesh position={[0, -0.13, 0.24]} scale={[0.5, 0.12, 0.42]}>
          <sphereGeometry args={[1, 24, 12]} />
          <meshBasicMaterial color="#03110d" />
        </mesh>
        <group position={[0, -0.16, -0.12]} rotation={[0.1 + boca * 0.62, 0, 0]}>
          <group position={[0, -0.02, 0.12]}>
            <mesh geometry={k.jaw.malha} material={k.pele} castShadow receiveShadow />
            <CacosM l={k.jaw.placas} />
            <mesh geometry={k.db} material={k.osso} castShadow />
            <mesh position={[0, 0.02, 0.22]} scale={[0.26, 0.05, 0.4]} castShadow>
              <sphereGeometry args={[1, 20, 12]} />
              <meshStandardMaterial color="#8e4a5c" roughness={1} />
            </mesh>
          </group>
        </group>
        <pointLight position={[0, -0.25, 0.35]} color="#6affc8" intensity={boca * 1.4} distance={1.4} decay={2} />
      </group>
      {/* pó de giz: saia rodopiando e queda constante */}
      {!semPo && (
        <>
          <Graos
            n={90}
            luz={0.75}
            cor="#cfe6de"
            f={(i) => {
              const q = po[i];
              const y = (q[1] + t * 0.13) % 1;
              const a = q[0] * 6.28 + t * (1.1 + q[2] * 0.8);
              const rr = (0.42 + (1 - y) * 0.75) * (0.8 + q[3] * 0.4) * B;
              return { p: [Math.cos(a) * rr, 0.05 + y * 0.85 + corpoY * 0.5, Math.sin(a) * rr * 0.75], tam: 0.32 + q[4] * 0.42, a: 0.2 * Math.sin(Math.PI * y) };
            }}
          />
          <Graos
            n={150}
            duro
            luz={0.95}
            f={(i) => {
              const q = po[i];
              const y = (q[1] + t * (0.22 + q[5] * 0.25)) % 1;
              return { p: [(q[0] - 0.5) * 2.5 * B + Math.sin(t + q[3] * 9) * 0.05, (2.6 + corpoY) * (1 - y), (q[2] - 0.5) * 1.5 + 0.3], tam: 0.012 + q[4] * 0.022, a: 0.75 * Math.sin(Math.PI * y) };
            }}
          />
        </>
      )}
    </group>
  );
};
