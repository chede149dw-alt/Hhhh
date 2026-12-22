// Cabelo em mechas "pétala": cada mecha é uma lâmina curva, larga na raiz e pontuda,
// com vinco no meio (corte em losango). Arestas duras no vinco, suave ao longo do comprimento.
import * as THREE from "three";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { rng } from "./util";

export type Mecha = {
  raiz: THREE.Vector3; // ponto no couro (coordenadas da cabeça; centro = 0, meia-aresta 0,625)
  dir: THREE.Vector3; // direção inicial
  curva: THREE.Vector3; // quanto a direção muda até a ponta (gravidade / cacho)
  comp: number;
  larg: number;
  vinco?: number; // altura do vinco (fração da largura)
  torcao?: number; // rad ao longo do comprimento
  cima?: THREE.Vector3; // lado "de fora" da lâmina (normal do vinco)
  pontos?: THREE.Vector3[]; // opcional: curva de Bézier cúbica (P0..P3) no lugar de raiz/dir/curva
  ponta?: number; // 0..1: quanto a ponta afina (1 = pontuda; 0.4 = arredondada)
};

let SEG = 10;

// perfil de largura: nasce em ~55 %, enche até ~35 % do comprimento e afina numa ponta
const perfil = (t: number) => {
  const a = Math.sin(Math.PI * (0.18 + 0.82 * t));
  return Math.pow(Math.max(a, 0), 0.85) * (1 - Math.pow(t, 6) * 0.15);
};

function lamina(m: Mecha, cor0: THREE.Color, cor1: THREE.Color): THREE.BufferGeometry {
  const vinco = m.vinco ?? 0.32;
  const tor = m.torcao ?? 0;
  // espinha
  const pts: THREE.Vector3[] = [];
  const tans: THREE.Vector3[] = [];
  const p = m.raiz.clone();
  const d0 = m.dir.clone().normalize();
  const ds = m.comp / SEG;
  if (m.pontos) {
    const bz = new THREE.CubicBezierCurve3(...(m.pontos as [THREE.Vector3, THREE.Vector3, THREE.Vector3, THREE.Vector3]));
    for (let i = 0; i <= SEG; i++) {
      pts.push(bz.getPoint(i / SEG));
      tans.push(bz.getTangent(i / SEG).normalize());
    }
  } else
    for (let i = 0; i <= SEG; i++) {
      const t = i / SEG;
      const d = d0.clone().addScaledVector(m.curva, t * t * 1.2 + t * 0.4).normalize();
      pts.push(p.clone());
      tans.push(d);
      p.addScaledVector(d, ds);
    }
  // referencial: "cima" = para fora da cabeça, ortogonalizado
  const up0 = (m.cima ? m.cima.clone() : m.raiz.clone().setY(m.raiz.y * 0.6)).normalize();
  // aresta: 0 = borda esq, 1 = vinco de cima, 2 = borda dir, 3 = vinco de baixo
  const ring: THREE.Vector3[][] = [];
  const cols: THREE.Color[] = [];
  for (let i = 0; i <= SEG; i++) {
    const t = i / SEG;
    const T = tans[i];
    const N = up0.clone().addScaledVector(T, -up0.dot(T)).normalize();
    const B = new THREE.Vector3().crossVectors(T, N).normalize();
    const a = tor * t;
    const Nr = N.clone().multiplyScalar(Math.cos(a)).addScaledVector(B, Math.sin(a));
    const Br = B.clone().multiplyScalar(Math.cos(a)).addScaledVector(N, -Math.sin(a));
    const pk = m.ponta ?? 1;
    const w = (m.larg / 2) * (pk >= 1 ? perfil(t) : Math.max(perfil(t), (1 - pk) * Math.sqrt(Math.max(0, 1 - t * t)) * 0.9));
    const c = pts[i];
    // borda levemente dobrada para baixo (lâmina côncava por baixo)
    ring.push([
      c.clone().addScaledVector(Br, -w).addScaledVector(Nr, -w * 0.18),
      c.clone().addScaledVector(Nr, w * vinco * 2),
      c.clone().addScaledVector(Br, w).addScaledVector(Nr, -w * 0.18),
      c.clone().addScaledVector(Nr, w * 0.1),
    ]);
    cols.push(cor0.clone().lerp(cor1, Math.pow(t, 1.4)));
  }
  // quatro tiras independentes (para vinco/bordas duros)
  const tiras: THREE.BufferGeometry[] = [];
  const faces: [number, number][] = [
    [0, 1],
    [1, 2],
    [2, 3],
    [3, 0],
  ];
  for (const [a, b] of faces) {
    const pos: number[] = [];
    const col: number[] = [];
    const idx: number[] = [];
    for (let i = 0; i <= SEG; i++) {
      for (const k of [a, b]) {
        const v = ring[i][k];
        pos.push(v.x, v.y, v.z);
        col.push(cols[i].r, cols[i].g, cols[i].b);
      }
    }
    for (let i = 0; i < SEG; i++) {
      const o = i * 2;
      idx.push(o, o + 2, o + 1, o + 1, o + 2, o + 3);
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
    g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3));
    g.setIndex(idx);
    g.computeVertexNormals();
    // ponta: todas as tiras convergem; garante normais sem NaN
    tiras.push(g.toNonIndexed());
  }
  // corrige orientação: se a tira de cima aponta para dentro, inverte tudo (DoubleSide resolve o resto)
  return mergeGeometries(tiras)!;
}

// ---------- estilos ----------
const v = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);

export type EstiloCabelo = {
  base: string; // cor da raiz / capacete de cabelo
  ponta: string; // cor das pontas
};

// casca por baixo das mechas (esconde o couro): topo recuado na frente, nuca e laterais finas
export function capacete(alto = 0.4, larg = 1.34, nucaL = 1.22): THREE.BufferGeometry[] {
  const top = new RoundedBoxGeometry(larg, alto, 1.3, 4, 0.16);
  top.translate(0, 0.67 - alto / 2, -0.06);
  const nuca = new RoundedBoxGeometry(nucaL, 0.9, 0.2, 3, 0.09);
  nuca.translate(0, 0.16, -0.62);
  return [top, nuca];
}

function corGeo(g: THREE.BufferGeometry, c: THREE.Color) {
  const n = g.getAttribute("position").count;
  const arr = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) arr.set([c.r, c.g, c.b], i * 3);
  g.setAttribute("color", new THREE.BufferAttribute(arr, 3));
  return g;
}

export function montar(mechas: Mecha[], est: EstiloCabelo, extras: THREE.BufferGeometry[] = []) {
  const c0 = new THREE.Color(est.base);
  const c1 = new THREE.Color(est.ponta);
  const parts = mechas.map((m) => lamina(m, c0, c1));
  for (const e of extras) {
    const ne = e.index ? e.toNonIndexed() : e;
    ne.deleteAttribute("uv");
    corGeo(ne, c0);
    parts.push(ne);
  }
  for (const p of parts) if (p.getAttribute("uv")) p.deleteAttribute("uv");
  return mergeGeometries(parts)!;
}

// Espetado e volumoso (protagonista): poucas mechas largas e grossas.
// Coroa em roseta, anel caindo, nuca em camadas, costeletas e franja pontuda sobre a testa.
export function cabeloEspetado(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  // coroa: roseta apontando para cima/fora/trás
  const nCoroa = 9;
  for (let i = 0; i < nCoroa; i++) {
    const a = (i / nCoroa) * Math.PI * 2 + j(0.2);
    const rr = 0.18 + r() * 0.12;
    const out = v(Math.cos(a), 0, Math.sin(a));
    ms.push({
      raiz: v(Math.cos(a) * rr, 0.6, Math.sin(a) * rr - 0.1),
      dir: out.clone().multiplyScalar(0.5).add(v(0, 1, -0.25)),
      curva: out.clone().multiplyScalar(0.3).add(v(0, -0.22, -0.1)),
      comp: 0.8 + r() * 0.24,
      larg: 0.5 + r() * 0.08,
      vinco: 0.42,
      torcao: j(0.45),
      cima: out.clone().add(v(0, 0.7, 0)),
    });
  }
  // miolo: 4 espetos quase verticais
  for (let i = 0; i < 4; i++) {
    const a = (i / 4) * Math.PI * 2 + 0.4;
    const out = v(Math.cos(a), 0, Math.sin(a));
    ms.push({
      raiz: v(Math.cos(a) * 0.07, 0.62, Math.sin(a) * 0.07 - 0.12),
      dir: out.clone().multiplyScalar(0.3).add(v(0, 1, -0.2)),
      curva: out.clone().multiplyScalar(0.15).add(v(0, -0.05, -0.15)),
      comp: 0.95 + r() * 0.15,
      larg: 0.46,
      vinco: 0.45,
      torcao: j(0.5),
      cima: out,
    });
  }
  // anel: da borda do topo para fora e caindo (dá a silhueta larga)
  const nAnel = 11;
  for (let i = 0; i < nAnel; i++) {
    const a = (i / nAnel) * Math.PI * 2 + j(0.1) + 0.3;
    if (Math.sin(a) > 0.45) continue; // a frente é da franja
    const out = v(Math.cos(a), 0, Math.sin(a));
    ms.push({
      raiz: v(Math.cos(a) * 0.52, 0.55, Math.sin(a) * 0.52 - 0.06),
      dir: out.clone().add(v(0, 0.45, 0)),
      curva: v(0, -1.15, 0).addScaledVector(out, 0.1),
      comp: 0.62 + r() * 0.16,
      larg: 0.6 + r() * 0.08,
      vinco: 0.4,
      torcao: j(0.35),
      cima: out.clone().add(v(0, 0.8, 0)),
    });
  }
  // nuca: três camadas caindo até a nuca
  for (let row = 0; row < 3; row++)
    for (let i = 0; i < 4; i++) {
      const x = -0.5 + i * 0.33 + j(0.03) + (row % 2) * 0.1;
      ms.push({
        raiz: v(x, 0.36 - row * 0.3, -0.68),
        dir: v(x * 0.5, -0.15, -1),
        curva: v(x * 0.3, -1.4, 0.45),
        comp: 0.48 + r() * 0.1 - row * 0.04,
        larg: 0.48,
        vinco: 0.36,
        torcao: j(0.25),
        cima: v(x * 0.4, 0.3, -1),
      });
    }
  // laterais: mechas que abraçam o lado da cabeça, varridas para trás
  for (const sx of [-1, 1])
    for (let i = 0; i < 3; i++) {
      ms.push({
        raiz: v(sx * 0.64, 0.52 - i * 0.03, 0.36 - i * 0.36),
        dir: v(sx * 0.55, -0.35, -0.2),
        curva: v(-sx * 0.55, -0.95, -0.25),
        comp: 0.62 - i * 0.03 + r() * 0.05,
        larg: 0.46,
        vinco: 0.34,
        torcao: j(0.2),
        cima: v(sx, 0.25, 0),
      });
    }
  // franja: nasce na quina de cima da testa, vem para a frente e cai em pontas sobre a testa
  const nF = 6;
  for (let i = 0; i < nF; i++) {
    const u = i / (nF - 1) - 0.5; // -0.5..0.5
    ms.push({
      raiz: v(u * 1.12, 0.63, 0.36),
      dir: v(u * 0.3, 0.1, 1),
      curva: v(u * 0.75 + j(0.08), -1.55, -0.55),
      comp: 0.55 + (i % 2) * 0.09 + Math.abs(u) * 0.08 + r() * 0.04,
      larg: 0.5 + r() * 0.05,
      vinco: 0.34,
      torcao: j(0.12) + u * 0.25,
      cima: v(u * 0.4, 0.15, 1),
    });
  }
  return montar(ms, est, capacete());
}

// Coque: penteado liso para trás, coque redondo no alto da nuca e mechas soltas emoldurando o rosto.
export function cabeloCoque(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  const CQ = v(0, 0.74, -0.66); // centro do coque
  // topo: mechas deitadas da testa até o coque
  const n = 7;
  for (let i = 0; i < n; i++) {
    const u = i / (n - 1) - 0.5;
    ms.push({
      raiz: v(0, 0, 0),
      dir: v(0, 0, 1),
      curva: v(0, 0, 0),
      comp: 1,
      pontos: [v(u * 1.12, 0.56, 0.66), v(u * 1.22, 0.86, 0.3), v(u * 1.05, 0.88, -0.35), v(u * 0.35 + j(0.03), CQ.y - 0.05, CQ.z + 0.05)],
      larg: 0.46,
      vinco: 0.14,
      ponta: 0.5,
      cima: v(u * 1.2, 1, 0),
    });
  }
  // laterais: por cima da orelha até o coque
  for (const sx of [-1, 1])
    for (let k = 0; k < 2; k++)
      ms.push({
        raiz: v(0, 0, 0),
        dir: v(0, 0, 1),
        curva: v(0, 0, 0),
        comp: 1,
        pontos: [v(sx * 0.66, 0.56 - k * 0.1, 0.6), v(sx * 0.8, 0.42 - k * 0.12, 0.2), v(sx * 0.78, 0.36 - k * 0.1, -0.45), v(sx * 0.3, CQ.y - 0.15 - k * 0.08, CQ.z)],
        larg: 0.44,
        vinco: 0.14,
        ponta: 0.5,
        cima: v(sx, 0.3, 0),
      });
  // nuca lisa
  for (let i = 0; i < 4; i++) {
    const x = -0.45 + i * 0.3;
    ms.push({
      raiz: v(0, 0, 0),
      dir: v(0, 0, 1),
      curva: v(0, 0, 0),
      comp: 1,
      pontos: [v(x * 1.05, -0.12, -0.7), v(x * 1.05, 0.2, -0.78), v(x * 0.8, 0.45, -0.78), v(x * 0.3, CQ.y - 0.1, CQ.z - 0.05)],
      larg: 0.42,
      vinco: 0.14,
      ponta: 0.5,
      cima: v(x, 0, -1),
    });
  }
  // coque: mechas enroladas em volta do eixo (para trás e para cima)
  const ax = v(0, 0.55, -1).normalize();
  const e1 = v(1, 0, 0);
  const e2 = new THREE.Vector3().crossVectors(ax, e1).normalize();
  const R = 0.3;
  for (let i = 0; i < 6; i++) {
    const a0 = (i / 6) * Math.PI * 2;
    const arc = (a: number, rr: number, h: number) =>
      CQ.clone().addScaledVector(e1, Math.cos(a) * rr).addScaledVector(e2, Math.sin(a) * rr).addScaledVector(ax, h);
    ms.push({
      raiz: v(0, 0, 0),
      dir: v(0, 0, 1),
      curva: v(0, 0, 0),
      comp: 1,
      pontos: [arc(a0, R * 0.95, 0.02), arc(a0 + 0.9, R * 1.08, 0.1), arc(a0 + 1.8, R * 0.9, 0.2), arc(a0 + 2.5, R * 0.45, 0.28)],
      larg: 0.3,
      vinco: 0.22,
      cima: ax.clone().multiplyScalar(0.5).add(v(Math.cos(a0 + 1.2), 0, Math.sin(a0 + 1.2))),
    });
  }
  // mechas soltas emoldurando o rosto
  for (const sx of [-1, 1])
    ms.push({
      raiz: v(0, 0, 0),
      dir: v(0, 0, 1),
      curva: v(0, 0, 0),
      comp: 1,
      pontos: [v(sx * 0.42, 0.62, 0.68), v(sx * 0.66, 0.5, 0.78), v(sx * 0.7, 0.1, 0.74), v(sx * 0.62 + sx * 0.04, -0.22, 0.7)],
      larg: 0.24,
      vinco: 0.24,
      torcao: sx * 0.4,
      cima: v(sx * 0.3, 0, 1),
    });
  const base = new THREE.SphereGeometry(R * 0.95, 20, 14);
  base.translate(CQ.x, CQ.y, CQ.z);
  return montar(ms, est, [...capacete(0.3, 1.27, 1.0), base]);
}

// Velho: cabelo branco penteado para trás, comprido na nuca, entradas na testa.
export function cabeloVelho(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  const Z = v(0, 0, 0);
  const n = 6;
  for (let i = 0; i < n; i++) {
    const u = i / (n - 1) - 0.5;
    ms.push({
      raiz: Z, dir: Z, curva: Z, comp: 1,
      pontos: [v(u * 1.05, 0.58, 0.52), v(u * 1.2, 0.77, 0.15), v(u * 1.22, 0.76, -0.5), v(u * 1.12 + j(0.05), 0.05, -0.8)],
      larg: 0.48,
      vinco: 0.22,
      ponta: 0.8,
      torcao: j(0.2),
      cima: v(u, 1, -0.2),
    });
  }
  // camada de baixo na nuca, caindo até os ombros
  for (let i = 0; i < 5; i++) {
    const x = -0.52 + i * 0.26;
    ms.push({
      raiz: Z, dir: Z, curva: Z, comp: 1,
      pontos: [v(x, 0.4, -0.7), v(x * 1.15, 0.2, -0.85), v(x * 1.2, -0.2, -0.9), v(x * 1.15 + j(0.05), -0.62, -0.84)],
      larg: 0.4,
      vinco: 0.3,
      torcao: j(0.25),
      cima: v(x, 0, -1),
    });
  }
  // laterais por cima das orelhas
  for (const sx of [-1, 1])
    for (let k = 0; k < 2; k++)
      ms.push({
        raiz: Z, dir: Z, curva: Z, comp: 1,
        pontos: [v(sx * 0.62, 0.52, 0.3 - k * 0.3), v(sx * 0.72, 0.36, 0.1 - k * 0.3), v(sx * 0.73, 0.0, -0.25 - k * 0.22), v(sx * 0.68, -0.38, -0.42 - k * 0.18)],
        larg: 0.42,
        vinco: 0.28,
        torcao: sx * 0.2,
        cima: v(sx, 0, 0),
      });
  return montar(ms, est, capacete(0.26, 1.28, 1.16));
}

// Barba comprida: mechas nascendo no queixo e bochechas, caindo em pontas; bigode em duas mechas.
export function barba(seed: number, est: EstiloCabelo): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  const Z = v(0, 0, 0);
  // fileira de cima (bochechas) e de baixo (queixo), as do meio mais compridas
  for (let row = 0; row < 2; row++) {
    const n = row === 0 ? 7 : 6;
    for (let i = 0; i < n; i++) {
      const u = i / (n - 1) - 0.5;
      const y0 = row === 0 ? -0.3 - (0.5 - Math.abs(u)) * 0.08 : -0.5;
      const L = (row === 0 ? 0.55 : 0.7) + (0.5 - Math.abs(u)) * 0.5 + j(0.05);
      const x0 = u * (row === 0 ? 1.18 : 0.95);
      ms.push({
        raiz: Z, dir: Z, curva: Z, comp: 1,
        pontos: [v(x0, y0, 0.6), v(x0 * 1.05, y0 - L * 0.35, 0.74 + row * 0.04), v(x0 * 0.85, y0 - L * 0.75, 0.74), v(x0 * 0.6 + j(0.04), y0 - L, 0.64)],
        larg: 0.34,
        vinco: 0.32,
        torcao: j(0.25),
        cima: v(u * 0.5, 0, 1),
      });
    }
  }
  // bigode
  for (const sx of [-1, 1])
    ms.push({
      raiz: Z, dir: Z, curva: Z, comp: 1,
      pontos: [v(sx * 0.04, -0.13, 0.66), v(sx * 0.2, -0.11, 0.72), v(sx * 0.36, -0.18, 0.72), v(sx * 0.48, -0.34, 0.66)],
      larg: 0.2,
      vinco: 0.3,
      cima: v(0, 0.3, 1),
    });
  return montar(ms, est);
}


// Trança (Lia): liso, repartido no meio, puxado para a nuca e uma trança comprida caindo nas costas.
export function cabeloTranca(seed: number, est: EstiloCabelo, comTopo = true): THREE.BufferGeometry {
  const r = rng(seed);
  const j = (a: number) => (r() - 0.5) * 2 * a;
  const ms: Mecha[] = [];
  const Z = v(0, 0, 0);
  const NUCA = v(0, -0.12, -0.74);
  if (comTopo) {
    // duas metades do topo (risca no meio), da testa até a nuca
    for (const sx of [-1, 1])
      for (let i = 0; i < 4; i++) {
        const u = (i + 0.5) / 4; // 0..1 a partir da risca
        const x0 = sx * (0.04 + u * 0.6);
        ms.push({
          raiz: Z, dir: Z, curva: Z, comp: 1,
          pontos: [v(x0, 0.62, 0.6), v(x0 * 1.25, 0.84, 0.25), v(x0 * 1.2, 0.72, -0.5), v(NUCA.x + sx * 0.08 + j(0.02), NUCA.y + 0.1, NUCA.z)],
          larg: 0.42,
          vinco: 0.16,
          ponta: 0.55,
          torcao: sx * 0.15,
          cima: v(x0, 1, 0),
        });
      }
    // laterais por cima da orelha
    for (const sx of [-1, 1])
      for (let k = 0; k < 2; k++)
        ms.push({
          raiz: Z, dir: Z, curva: Z, comp: 1,
          pontos: [v(sx * 0.66, 0.5 - k * 0.12, 0.55), v(sx * 0.8, 0.3 - k * 0.1, 0.15), v(sx * 0.76, 0.12 - k * 0.1, -0.45), v(sx * 0.15, NUCA.y + 0.02, NUCA.z)],
          larg: 0.42,
          vinco: 0.15,
          ponta: 0.55,
          cima: v(sx, 0.2, 0),
        });
    // nuca lisa
    for (let i = 0; i < 4; i++) {
      const x = -0.45 + i * 0.3;
      ms.push({
        raiz: Z, dir: Z, curva: Z, comp: 1,
        pontos: [v(x * 1.05, 0.5, -0.74), v(x * 1.1, 0.25, -0.8), v(x * 0.8, 0.0, -0.8), v(x * 0.2, NUCA.y, NUCA.z - 0.02)],
        larg: 0.4,
        vinco: 0.15,
        ponta: 0.55,
        cima: v(x, 0, -1),
      });
    }
    // mechas soltas na frente das orelhas (emolduram o rosto)
    for (const sx of [-1, 1])
      ms.push({
        raiz: Z, dir: Z, curva: Z, comp: 1,
        pontos: [v(sx * 0.3, 0.64, 0.68), v(sx * 0.6, 0.55, 0.8), v(sx * 0.72, 0.05, 0.75), v(sx * 0.7, -0.35, 0.68)],
        larg: 0.26,
        vinco: 0.24,
        torcao: sx * 0.5,
        cima: v(sx * 0.3, 0, 1),
      });
  }
  // a trança: gomos alternados, cada um cruzando de um lado para o outro
  const N = 9;
  for (let k = 0; k < N; k++) {
    const sx = k % 2 ? 1 : -1;
    const y0 = -0.08 - k * 0.2;
    const zb = -0.74 + k * 0.012;
    const w = 0.3 - k * 0.012;
    ms.push({
      raiz: Z, dir: Z, curva: Z, comp: 1,
      pontos: [v(sx * 0.13, y0, zb), v(sx * 0.1, y0 - 0.09, zb - 0.12), v(-sx * 0.06, y0 - 0.2, zb - 0.12), v(-sx * 0.12, y0 - 0.3, zb)],
      larg: w,
      vinco: 0.42,
      ponta: 0.45,
      cima: v(sx * 0.4, 0, -1),
    });
  }
  // pontinha solta depois do laço
  const yf = -0.08 - N * 0.2;
  for (let i = 0; i < 3; i++) {
    const x = (i - 1) * 0.06;
    ms.push({
      raiz: Z, dir: Z, curva: Z, comp: 1,
      pontos: [v(x, yf + 0.02, -0.64), v(x * 1.5, yf - 0.08, -0.68), v(x * 2.5, yf - 0.18, -0.66), v(x * 3, yf - 0.3, -0.6)],
      larg: 0.16,
      vinco: 0.3,
      cima: v(0, 0, -1),
    });
  }
  const extras: THREE.BufferGeometry[] = comTopo ? capacete(0.3, 1.27, 1.0) : [];
  const g = montar(ms, est, extras);
  return g;
}

// Versões leves para a multidão (poucas mechas, poucos segmentos, cor cinza para tingir por instância).
export function cabeloMultidao(tipo: number, seed: number): THREE.BufferGeometry {
  const old = SEG;
  SEG = 4;
  const est = { base: "#9a9a9a", ponta: "#ffffff" };
  let g: THREE.BufferGeometry;
  if (tipo === 0) g = cabeloEspetado(seed, est);
  else if (tipo === 1) g = cabeloCoque(seed, est);
  else g = cabeloVelho(seed, est);
  SEG = old;
  return g;
}

let _mat: THREE.MeshStandardMaterial | null = null;
export function matCabelo() {
  if (!_mat)
    _mat = new THREE.MeshStandardMaterial({
      vertexColors: true,
      roughness: 0.55,
      metalness: 0,
      side: THREE.DoubleSide,
      envMapIntensity: 0.8,
    });
  return _mat;
}
