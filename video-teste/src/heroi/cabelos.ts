// Cabelos do filme 3 (mesmo sistema de mechas "pétala").
import * as THREE from "three";
import { Mecha, EstiloCabelo, montar, capacete } from "../bussola/lib/cabelo";
import { rng } from "../bussola/lib/util";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";

// casca arredondada (topo + metade de trás), sem a placa reta da nuca
function casca(alto = 0.3, larg = 1.3): THREE.BufferGeometry[] {
  const top = new RoundedBoxGeometry(larg, alto, 1.3, 4, 0.14);
  top.translate(0, 0.67 - alto / 2, -0.06);
  const tras = new RoundedBoxGeometry(1.36, 0.98, 0.78, 4, 0.3);
  tras.translate(0, 0.14, -0.33);
  return [top, tras];
}

const v = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const Z = v(0, 0, 0);
const bz = (p: THREE.Vector3[], larg: number, o: Partial<Mecha> = {}): Mecha => ({ raiz: Z, dir: Z, curva: Z, comp: 1, pontos: p, larg, ...o });

// Davi: franjão de lado saindo por baixo do boné virado; costeletas e nuca curtas (o boné cobre o topo)
export function cabeloDavi(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  // franja grande varrida para a direita da imagem (para -x do boneco)
  for (let i = 0; i < 6; i++) {
    const u = i / 5;
    const x0 = 0.5 - u * 0.95;
    ms.push(bz([v(x0, 0.6, 0.42), v(x0 - 0.12, 0.66, 0.74), v(x0 - 0.32, 0.42, 0.8), v(x0 - 0.42 + j(0.04), 0.2 - u * 0.06, 0.72)], 0.42, { vinco: 0.34, torcao: -0.25, cima: v(-0.2, 0.3, 1) }));
  }
  // mechas laterais escapando do boné
  for (const sx of [-1, 1])
    for (let k = 0; k < 2; k++)
      ms.push(bz([v(sx * 0.62, 0.42, 0.25 - k * 0.42), v(sx * 0.76, 0.24, 0.18 - k * 0.42), v(sx * 0.74, 0.02, 0.06 - k * 0.4), v(sx * 0.68, -0.14, -0.06 - k * 0.38)], 0.4, { vinco: 0.3, torcao: sx * 0.3, cima: v(sx, 0, 0) }));
  // nuca
  for (let i = 0; i < 4; i++) {
    const x = -0.45 + i * 0.3;
    ms.push(bz([v(x, 0.35, -0.7), v(x * 1.1, 0.12, -0.8), v(x * 1.1, -0.05, -0.78), v(x * 1.05 + j(0.03), -0.2, -0.72)], 0.4, { vinco: 0.32, torcao: j(0.3), cima: v(x, 0, -1) }));
  }
  return montar(ms, est, casca(0.3, 1.3));
}

// Bia: dois coquinhos fofos no alto (bolas de cachinhos) + franjinha
export const COQUE_BIA = (sx: number) => v(sx * 0.42, 0.82, -0.02);
export function cabeloBia(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  // topo puxado para os coquinhos
  for (const sx of [-1, 1]) {
    const C = COQUE_BIA(sx);
    for (let i = 0; i < 4; i++) {
      const z = 0.5 - i * 0.36;
      ms.push(bz([v(sx * 0.05, 0.62, z), v(sx * 0.3, 0.74, z * 0.85), v(C.x, C.y - 0.12, C.z + z * 0.3), v(C.x - sx * 0.02, C.y - 0.05, C.z + z * 0.12)], 0.44, { vinco: 0.14, ponta: 0.5, cima: v(sx * 0.3, 1, 0) }));
    }
    for (let i = 0; i < 2; i++) {
      const x = sx * (0.25 + i * 0.25);
      ms.push(bz([v(x, -0.12, -0.72), v(x * 1.1, 0.25, -0.8), v(C.x, C.y - 0.3, C.z - 0.4), v(C.x, C.y - 0.08, C.z - 0.1)], 0.42, { vinco: 0.14, ponta: 0.5, cima: v(x, 0, -1) }));
    }
    // a bola de cachinhos
    const n = 16;
    for (let i = 0; i < n; i++) {
      const fi = Math.acos(1 - (2 * (i + 0.5)) / n);
      const th = i * 2.39996;
      const nrm = v(Math.sin(fi) * Math.cos(th), Math.cos(fi), Math.sin(fi) * Math.sin(th));
      if (nrm.y < -0.55) continue;
      const raiz = C.clone().addScaledVector(nrm, 0.16);
      const t1 = new THREE.Vector3().crossVectors(nrm, v(0, 1, 0.01)).normalize();
      ms.push({ raiz, dir: nrm.clone().add(v(0, 0.2, 0)), curva: nrm.clone().multiplyScalar(-1.4).addScaledVector(t1, 0.9), comp: 0.22 + r() * 0.05, larg: 0.3, vinco: 0.45, torcao: 1.0 + j(0.4), cima: nrm });
    }
  }
  // franjinha reta
  for (let i = 0; i < 6; i++) {
    const u = i / 5 - 0.5;
    ms.push(bz([v(u * 1.06, 0.62, 0.42), v(u * 1.06, 0.8, 0.74), v(u * 1.04, 0.52, 0.8), v(u * 1.02 + j(0.02), 0.3, 0.72)], 0.32, { vinco: 0.3, ponta: 0.55, cima: v(u * 0.3, 0.2, 1) }));
  }
  const bolas = [-1, 1].map((sx) => {
    const g = new THREE.SphereGeometry(0.2, 14, 10);
    const C = COQUE_BIA(sx);
    g.translate(C.x, C.y, C.z);
    return g;
  });
  return montar(ms, est, [...casca(0.32, 1.3), ...bolas]);
}

// Ventania: espetado para trás e para cima, como se o vento estivesse sempre soprando
export function cabeloVentania(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  for (let k = 0; k < 3; k++)
    for (let i = 0; i < 6; i++) {
      const u = i / 5 - 0.5;
      const z0 = 0.4 - k * 0.42;
      ms.push({ raiz: v(u * 1.05, 0.58 - k * 0.04, z0), dir: v(u * 0.4, 0.9, -1.0), curva: v(u * 0.2, -0.1, -0.6), comp: 0.75 + r() * 0.25 - k * 0.05, larg: 0.42, vinco: 0.44, torcao: j(0.5), cima: v(u * 0.5, 1, 0.3) });
    }
  for (const sx of [-1, 1])
    for (let i = 0; i < 2; i++)
      ms.push({ raiz: v(sx * 0.62, 0.4 - i * 0.2, 0.2 - i * 0.3), dir: v(sx * 0.5, 0.3, -1), curva: v(0, 0.1, -0.4), comp: 0.55, larg: 0.4, vinco: 0.4, torcao: j(0.3), cima: v(sx, 0.4, 0) });
  // mecha caindo na testa
  ms.push(bz([v(-0.2, 0.62, 0.45), v(-0.1, 0.72, 0.76), v(0.15, 0.45, 0.8), v(0.3, 0.25, 0.72)], 0.3, { vinco: 0.36, cima: v(0, 0.3, 1) }));
  return montar(ms, est, casca(0.34, 1.3));
}

// mãe: coque de cachos baixo na nuca + cachinhos emoldurando
export function cabeloCachosCoque(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  const C = v(0, 0.35, -0.82);
  for (let i = 0; i < 7; i++) {
    const u = i / 6 - 0.5;
    ms.push(bz([v(u * 1.1, 0.6, 0.55), v(u * 1.2, 0.82, 0.1), v(u * 1.0, 0.65, -0.6), v(C.x + u * 0.4, C.y + 0.1, C.z + 0.1)], 0.42, { vinco: 0.16, ponta: 0.6, cima: v(u, 1, 0) }));
  }
  const n = 20;
  for (let i = 0; i < n; i++) {
    const fi = Math.acos(1 - (2 * (i + 0.5)) / n);
    const th = i * 2.39996;
    const nrm = v(Math.sin(fi) * Math.cos(th), Math.cos(fi), Math.sin(fi) * Math.sin(th));
    if (nrm.z > 0.6) continue;
    const raiz = C.clone().addScaledVector(nrm, 0.22);
    const t1 = new THREE.Vector3().crossVectors(nrm, v(0, 1, 0.01)).normalize();
    ms.push({ raiz, dir: nrm.clone(), curva: nrm.clone().multiplyScalar(-1.4).addScaledVector(t1, 1), comp: 0.26, larg: 0.32, vinco: 0.45, torcao: 1.1 + j(0.3), cima: nrm });
  }
  for (const sx of [-1, 1]) {
    const raiz = v(sx * 0.62, 0.45, 0.5);
    ms.push({ raiz, dir: v(sx * 0.3, -1, 0.2), curva: v(-sx * 0.8, -0.3, 0.6), comp: 0.4, larg: 0.26, vinco: 0.45, torcao: sx * 1.4, cima: v(sx, 0, 0.3) });
  }
  const bola = new THREE.SphereGeometry(0.24, 14, 10);
  bola.translate(C.x, C.y, C.z);
  return montar(ms, est, [...casca(0.3, 1.28), bola]);
}

// curtinho e arrumado (salva-vidas, sorveteiro, pescador por baixo do chapéu)
export function cabeloCurtinho(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  for (let i = 0; i < 6; i++) {
    const u = i / 5 - 0.5;
    ms.push(bz([v(u * 1.1, 0.6, 0.55), v(u * 1.2, 0.76, 0.2), v(u * 1.2, 0.72, -0.3), v(u * 1.1 + j(0.03), 0.4, -0.72)], 0.44, { vinco: 0.2, ponta: 0.7, cima: v(u, 1, 0) }));
  }
  ms.push(bz([v(-0.4, 0.62, 0.58), v(-0.1, 0.78, 0.76), v(0.25, 0.66, 0.78), v(0.45, 0.52, 0.7)], 0.32, { vinco: 0.3, cima: v(0, 0.4, 1) }));
  return montar(ms, est, casca(0.28, 1.3));
}

// surfista: comprido, ondulado e bagunçado
export function cabeloSurfista(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  for (let i = 0; i < 8; i++) {
    const a = -Math.PI * 0.95 + (i / 7) * Math.PI * 0.9;
    const x = Math.cos(a) * 0.7,
      z = Math.sin(a) * 0.7 - 0.05;
    ms.push(bz([v(x * 0.5, 0.62, z * 0.4 + 0.1), v(x * 1.15, 0.6, z * 1.1), v(x * 1.2, 0.0, z * 1.15), v(x * 1.25 + j(0.08), -0.55, z * 1.1)], 0.42, { vinco: 0.3, torcao: j(0.9), cima: v(x, 0.2, z) }));
  }
  for (let i = 0; i < 5; i++) {
    const u = i / 4 - 0.5;
    ms.push(bz([v(u * 1.0, 0.62, 0.4), v(u * 1.1, 0.8, 0.72), v(u * 1.3, 0.4, 0.78), v(u * 1.5 + j(0.05), 0.15, 0.72)], 0.36, { vinco: 0.32, torcao: u * 0.6, cima: v(u * 0.3, 0.3, 1) }));
  }
  return montar(ms, est, casca(0.32, 1.32));
}

// vovó: cachinhos brancos curtos, como bolinhas fofas (vão por baixo do chapéu de sol)
export function cabeloVovo(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const bolas: THREE.BufferGeometry[] = [];
  const aneis = [
    { y: 0.5, rr: 0.6, n: 13 },
    { y: 0.22, rr: 0.68, n: 13 },
    { y: -0.05, rr: 0.66, n: 11 },
  ];
  for (const A of aneis)
    for (let i = 0; i < A.n; i++) {
      const a = (i / A.n) * Math.PI * 2 + A.y;
      const x = Math.cos(a) * A.rr,
        z = Math.sin(a) * A.rr - 0.04;
      if (z > 0.3 - (A.y < 0.3 ? 0.25 : 0)) continue;
      const g = new THREE.IcosahedronGeometry(0.15 + r() * 0.04, 1);
      g.translate(x, A.y, z);
      bolas.push(g);
    }
  return montar([], est, [...casca(0.32, 1.3), ...bolas]);
}
