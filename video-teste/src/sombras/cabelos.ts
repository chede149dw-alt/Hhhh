// Cabelos novos do filme 2, no mesmo sistema de mechas "pétala" do filme 1.
import * as THREE from "three";
import { Mecha, EstiloCabelo, montar, capacete } from "../bussola/lib/cabelo";
import { rng } from "../bussola/lib/util";

const v = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const Z = v(0, 0, 0);
const bz = (p: THREE.Vector3[], larg: number, o: Partial<Mecha> = {}): Mecha => ({ raiz: Z, dir: Z, curva: Z, comp: 1, pontos: p, larg, ...o });

// pontos de amarração das maria-chiquinhas (coordenadas da cabeça)
export const LACO_NARA = (sx: number) => v(sx * 0.8, 0.36, -0.12);

// Nara: repartido no meio, tudo puxado para duas maria-chiquinhas altas e fofas; franja arredondada.
export function cabeloChiquinhas(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  for (const sx of [-1, 1]) {
    const L = LACO_NARA(sx);
    // topo: da risca até o laço
    for (let i = 0; i < 5; i++) {
      const z = 0.5 - i * 0.24;
      ms.push(bz([v(sx * 0.05, 0.63, z), v(sx * 0.5, 0.8, z * 0.92), v(sx * 0.8, 0.62, z * 0.6 - 0.04), v(L.x - sx * 0.05, L.y + 0.04 + j(0.02), L.z + z * 0.12)], 0.5, { vinco: 0.14, ponta: 0.5, cima: v(sx * 0.6, 1, 0) }));
    }
    // nuca: de baixo para cima até o laço
    for (let i = 0; i < 3; i++) {
      const x = sx * (0.12 + i * 0.2);
      ms.push(bz([v(x, -0.18, -0.72), v(x * 1.1, 0.12, -0.84), v(sx * 0.62, 0.3, -0.62), v(L.x - sx * 0.04, L.y - 0.02, L.z - 0.02)], 0.46, { vinco: 0.14, ponta: 0.5, cima: v(x, 0, -1) }));
    }
    // mecha na frente da orelha
    ms.push(bz([v(sx * 0.5, 0.6, 0.66), v(sx * 0.72, 0.5, 0.74), v(sx * 0.74, 0.18, 0.72), v(sx * 0.7, -0.12, 0.66)], 0.26, { vinco: 0.24, torcao: sx * 0.4, cima: v(sx * 0.3, 0, 1) }));
    // coroa de trás: do alto da cabeça puxado para o laço (cobre a nuca)
    for (let i = 0; i < 3; i++) {
      const z = -0.25 - i * 0.18;
      ms.push(bz([v(sx * 0.05, 0.63, z), v(sx * 0.32, 0.66, z - 0.42), v(sx * 0.66, 0.5, -0.66 + i * 0.05), v(L.x - sx * 0.05, L.y + 0.02, L.z - 0.04)], 0.48, { vinco: 0.14, ponta: 0.5, cima: v(sx * 0.3, 0.6, -1) }));
    }
    // a maria-chiquinha: leque fofo saindo do laço para fora e para cima, caindo em cachinhos
    const n = 13;
    for (let i = 0; i < n; i++) {
      const a = (i / n) * Math.PI * 2;
      const espalha = v(0, Math.cos(a) * 0.3, Math.sin(a) * 0.34);
      const dir = v(sx * 0.78, 0.42, -0.12).normalize();
      const L0 = L.clone().add(v(sx * 0.08, 0, 0));
      const comp = 0.84 + r() * 0.2;
      ms.push(
        bz(
          [
            L0,
            L0.clone().addScaledVector(dir, comp * 0.45).add(espalha.clone().multiplyScalar(0.7)),
            L0.clone().addScaledVector(dir, comp * 0.85).add(v(sx * 0.15, -0.2, 0)).add(espalha.clone().multiplyScalar(1.15)),
            L0.clone().add(v(sx * comp * 0.82, -0.62 + j(0.08), 0)).add(espalha.clone().multiplyScalar(0.95)),
          ],
          0.5 + r() * 0.06,
          { vinco: 0.4, ponta: 0.8, torcao: j(0.5), cima: espalha.clone().normalize().add(v(0, 0.5, 0)) }
        )
      );
    }
  }
  // franja: mechas arredondadas caindo sobre a testa, sem cobrir as sobrancelhas
  const nF = 6;
  for (let i = 0; i < nF; i++) {
    const u = i / (nF - 1) - 0.5;
    const x = u * 1.06;
    ms.push(bz([v(x, 0.62, 0.4), v(x * 1.04, 0.84, 0.72), v(x * 1.02, 0.52, 0.82), v(x + j(0.03), 0.26 + Math.abs(u) * 0.08, 0.72)], 0.38, { vinco: 0.3, ponta: 0.6, torcao: u * 0.3, cima: v(u * 0.3, 0.2, 1) }));
  }
  const bolas = [-1, 1].map((sx) => {
    const g = new THREE.SphereGeometry(0.17, 14, 10);
    const L = LACO_NARA(sx);
    g.translate(L.x + sx * 0.06, L.y, L.z);
    return g;
  });
  return montar(ms, est, [...capacete(0.32, 1.3, 1.08), ...bolas]);
}

// Caco: cachos pretos volumosos (muitas mechas curtas que enrolam de volta).
export function cabeloCachos(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  const cacho = (raiz: THREE.Vector3, normal: THREE.Vector3, comp: number, larg: number) => {
    const n = normal.clone().normalize();
    const t1 = new THREE.Vector3().crossVectors(n, v(0, 1, 0.01)).normalize();
    const lado = j(1) > 0 ? 1 : -1;
    ms.push({
      raiz,
      dir: n.clone().add(v(0, 0.35, 0)),
      curva: n.clone().multiplyScalar(-1.3).addScaledVector(t1, lado * 0.9).add(v(0, -0.4, 0)),
      comp,
      larg,
      vinco: 0.46,
      torcao: lado * (0.9 + r() * 0.6),
      cima: n.clone().add(v(0, 0.4, 0)),
    });
  };
  // cúpula: anéis de cachos do topo até a altura das orelhas
  const aneis = [
    { y: 0.66, rr: 0.0, n: 1 },
    { y: 0.66, rr: 0.26, n: 6 },
    { y: 0.6, rr: 0.5, n: 10 },
    { y: 0.42, rr: 0.66, n: 13 },
    { y: 0.18, rr: 0.7, n: 12 },
    { y: -0.08, rr: 0.7, n: 9 },
  ];
  for (const A of aneis)
    for (let i = 0; i < A.n; i++) {
      const a = (i / A.n) * Math.PI * 2 + j(0.15) + A.y;
      const x = Math.cos(a) * A.rr,
        z = Math.sin(a) * A.rr - 0.05;
      // não cobre o rosto: na frente só acima da testa
      if (z > 0.3 && A.y < 0.5) continue;
      if (A.y < 0.0 && z > -0.2) continue;
      const nrm = v(x, Math.max(0.2, A.y + 0.4), z);
      cacho(v(x, A.y, z), nrm, 0.36 + r() * 0.14, 0.4 + r() * 0.06);
    }
  // franja de cachinhos sobre a testa
  for (let i = 0; i < 5; i++) {
    const u = i / 4 - 0.5;
    cacho(v(u * 1.0, 0.58, 0.5), v(u * 0.6, 0.3, 1), 0.34, 0.36);
  }
  return montar(ms, est, capacete(0.46, 1.36, 1.26));
}

// Juca: curtinho e bagunçado, com um tufo espetado no alto.
export function cabeloTufo(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  // anel de pontinhas
  for (let i = 0; i < 14; i++) {
    const a = (i / 14) * Math.PI * 2 + j(0.1);
    const out = v(Math.cos(a), 0, Math.sin(a));
    if (Math.sin(a) > 0.6) continue;
    ms.push({ raiz: v(Math.cos(a) * 0.5, 0.56, Math.sin(a) * 0.5 - 0.05), dir: out.clone().add(v(0, 0.5, 0)), curva: v(0, -0.9, 0).addScaledVector(out, 0.2), comp: 0.34 + r() * 0.1, larg: 0.42, vinco: 0.4, torcao: j(0.4), cima: out.clone().add(v(0, 0.6, 0)) });
  }
  // nuca curta
  for (let i = 0; i < 4; i++) {
    const x = -0.45 + i * 0.3;
    ms.push({ raiz: v(x, 0.3, -0.68), dir: v(x * 0.3, -0.2, -1), curva: v(0, -1.2, 0.4), comp: 0.34, larg: 0.42, vinco: 0.35, torcao: j(0.3), cima: v(x, 0.2, -1) });
  }
  // franjinha
  for (let i = 0; i < 4; i++) {
    const u = i / 3 - 0.5;
    ms.push({ raiz: v(u * 1.0, 0.62, 0.38), dir: v(u * 0.3, 0.2, 1), curva: v(u * 0.6 + j(0.1), -1.5, -0.4), comp: 0.4 + j(0.05), larg: 0.44, vinco: 0.34, torcao: u * 0.4, cima: v(u * 0.3, 0.2, 1) });
  }
  // o tufo: duas mechas altas curvando para a frente (broto)
  ms.push(bz([v(0.02, 0.6, -0.05), v(0.0, 1.08, -0.12), v(0.04, 1.26, 0.22), v(0.1, 1.06, 0.44)], 0.36, { vinco: 0.42, cima: v(0, 0.2, 1) }));
  ms.push(bz([v(-0.06, 0.6, -0.1), v(-0.2, 0.96, -0.2), v(-0.34, 1.06, 0.02), v(-0.38, 0.9, 0.18)], 0.28, { vinco: 0.42, cima: v(-1, 0.4, 0.2) }));
  return montar(ms, est, capacete(0.3, 1.28, 1.1));
}

// Acendedor: cabelo cinza ralo nas laterais e nuca (a cartola cobre o topo) + bigodão de pontas viradas.
export function cabeloAcendedor(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  for (let i = 0; i < 5; i++) {
    const x = -0.5 + i * 0.25;
    ms.push(bz([v(x, 0.42, -0.7), v(x * 1.15, 0.2, -0.8), v(x * 1.2, -0.12, -0.82), v(x * 1.2 + j(0.04), -0.42, -0.74)], 0.36, { vinco: 0.3, torcao: j(0.25), cima: v(x, 0, -1) }));
  }
  for (const sx of [-1, 1])
    for (let k = 0; k < 2; k++)
      ms.push(bz([v(sx * 0.64, 0.42, 0.22 - k * 0.34), v(sx * 0.74, 0.22, 0.12 - k * 0.32), v(sx * 0.76, -0.05, -0.1 - k * 0.28), v(sx * 0.72, -0.32, -0.2 - k * 0.22)], 0.36, { vinco: 0.3, torcao: sx * 0.2, cima: v(sx, 0, 0) }));
  return montar(ms, est, capacete(0.18, 1.28, 1.14));
}
export function bigode(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  void seed;
  const ms: Mecha[] = [];
  for (const sx of [-1, 1]) {
    ms.push(bz([v(sx * 0.04, -0.12, 0.67), v(sx * 0.32, -0.08, 0.74), v(sx * 0.66, -0.26, 0.74), v(sx * 0.86, -0.02, 0.66)], 0.26, { vinco: 0.34, torcao: sx * 0.3, cima: v(0, 0.4, 1) }));
    ms.push(bz([v(sx * 0.06, -0.17, 0.67), v(sx * 0.3, -0.16, 0.73), v(sx * 0.56, -0.3, 0.72), v(sx * 0.74, -0.16, 0.66)], 0.18, { vinco: 0.3, cima: v(0, 0.2, 1) }));
  }
  // cavanhaque fino
  ms.push(bz([v(0, -0.44, 0.66), v(0.02, -0.56, 0.72), v(0.0, -0.7, 0.7), v(0.03, -0.82, 0.62)], 0.16, { vinco: 0.3, cima: v(0, 0, 1) }));
  return montar(ms, est);
}

// Mãe: cabelo ondulado nas laterais saindo de um lenço amarrado na cabeça.
export function cabeloLenco(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  for (const sx of [-1, 1])
    for (let k = 0; k < 3; k++) {
      const z = 0.4 - k * 0.42;
      ms.push(bz([v(sx * 0.66, 0.36, z), v(sx * 0.86, 0.0, z - 0.05), v(sx * 0.7, -0.32, z - 0.08), v(sx * 0.88 + j(0.05), -0.7, z - 0.1)], 0.42, { vinco: 0.3, torcao: sx * 0.6, cima: v(sx, 0, 0) }));
    }
  for (let i = 0; i < 4; i++) {
    const x = -0.42 + i * 0.28;
    ms.push(bz([v(x, 0.3, -0.72), v(x * 1.1, -0.05, -0.86), v(x * 0.9, -0.35, -0.8), v(x * 1.1 + j(0.05), -0.72, -0.86)], 0.42, { vinco: 0.3, torcao: j(0.6), cima: v(x, 0, -1) }));
  }
  // franja de lado aparecendo sob o lenço
  ms.push(bz([v(-0.5, 0.5, 0.66), v(-0.1, 0.52, 0.8), v(0.25, 0.42, 0.78), v(0.5, 0.3, 0.7)], 0.3, { vinco: 0.3, cima: v(0, 0.3, 1) }));
  return montar(ms, est, capacete(0.24, 1.28, 1.14));
}

// curto e penteado (pai, ferreiro)
export function cabeloCurto(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  for (let i = 0; i < 6; i++) {
    const u = i / 5 - 0.5;
    ms.push(bz([v(u * 1.1, 0.6, 0.55), v(u * 1.2, 0.8, 0.2), v(u * 1.2, 0.74, -0.3), v(u * 1.1 + j(0.04), 0.36, -0.74)], 0.46, { vinco: 0.22, ponta: 0.7, cima: v(u, 1, 0) }));
  }
  for (const sx of [-1, 1]) ms.push(bz([v(sx * 0.64, 0.5, 0.3), v(sx * 0.74, 0.3, 0.1), v(sx * 0.74, 0.1, -0.3), v(sx * 0.7, -0.1, -0.5)], 0.42, { vinco: 0.2, ponta: 0.7, cima: v(sx, 0, 0) }));
  ms.push(bz([v(-0.3, 0.62, 0.6), v(0.0, 0.74, 0.8), v(0.3, 0.62, 0.8), v(0.5, 0.5, 0.72)], 0.34, { vinco: 0.3, cima: v(0, 0.4, 1) }));
  return montar(ms, est, capacete(0.3, 1.3, 1.16));
}
export function barbaCurta(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  const n = 8;
  for (let i = 0; i < n; i++) {
    const u = i / (n - 1) - 0.5;
    const x0 = u * 1.2;
    const y0 = -0.26 - (0.5 - Math.abs(u)) * 0.12;
    ms.push(bz([v(x0, y0, 0.6), v(x0 * 1.04, y0 - 0.14, 0.72), v(x0 * 0.9, y0 - 0.3, 0.72), v(x0 * 0.8 + j(0.03), y0 - 0.4, 0.64)], 0.34, { vinco: 0.32, torcao: j(0.3), cima: v(u * 0.5, 0, 1) }));
  }
  for (const sx of [-1, 1]) ms.push(bz([v(sx * 0.04, -0.13, 0.66), v(sx * 0.2, -0.11, 0.72), v(sx * 0.34, -0.17, 0.72), v(sx * 0.44, -0.28, 0.66)], 0.2, { vinco: 0.3, cima: v(0, 0.3, 1) }));
  return montar(ms, est);
}
