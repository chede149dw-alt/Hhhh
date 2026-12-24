// Técnica aprendida com o dragão da referência 4: corpo por varredura (espinha + seções esculpidas) e escamas
// GROSSAS em fileiras alternadas, alinhadas à superfície, com borda dourada e tamanho por região.
import * as THREE from "three";
import React, { useLayoutEffect, useMemo, useRef } from "react";
import { rng, V3 } from "../bussola/lib/util";

const G = Math.PI / 180;
export type Relevo = { s: number; f: number; a: number; ds: number; df: number }; // posição s (m), ângulo f (graus), altura, larguras
export type Corpo = {
  espinha: V3[]; // do focinho para a cauda (x = 0)
  tab: [number, number, number, number][]; // [s, meia largura, altura p/ cima, altura p/ baixo]
  relevos: Relevo[];
  expo?: number;
};
// f: -90 = barriga, 0 = lado, 90 = topo. lado: +1 direita, -1 esquerda
export class Superficie {
  curva: THREE.CatmullRomCurve3;
  L: number;
  constructor(public c: Corpo) {
    this.curva = new THREE.CatmullRomCurve3(c.espinha.map((p) => new THREE.Vector3(...p)), false, "centripetal");
    this.curva.arcLengthDivisions = 400;
    this.L = this.curva.getLength();
  }
  private t(s: number, k: 1 | 2 | 3) {
    const T = this.c.tab;
    if (s <= T[0][0]) return T[0][k];
    for (let i = 1; i < T.length; i++)
      if (s <= T[i][0]) {
        const u = (s - T[i - 1][0]) / (T[i][0] - T[i - 1][0]);
        const q0 = T[Math.max(0, i - 2)][k],
          q1 = T[i - 1][k],
          q2 = T[i][k],
          q3 = T[Math.min(T.length - 1, i + 1)][k];
        return 0.5 * (2 * q1 + (q2 - q0) * u + (2 * q0 - 5 * q1 + 4 * q2 - q3) * u * u + (3 * q1 - q0 - 3 * q2 + q3) * u * u * u);
      }
    return T[T.length - 1][k];
  }
  ponto(s: number, ang: number): THREE.Vector3 {
    // ang em radianos: 0 = direita, PI/2 = topo
    const u = Math.min(1, Math.max(0, s / this.L));
    const c = this.curva.getPointAt(u);
    const T = this.curva.getTangentAt(u);
    const B = new THREE.Vector3(1, 0, 0);
    const N = new THREE.Vector3().crossVectors(B, T).normalize();
    if (N.y < 0 && Math.abs(T.y) < 0.75) N.negate();
    const co = Math.cos(ang),
      se = Math.sin(ang);
    const w = this.t(s, 1),
      h = se > 0 ? this.t(s, 2) : this.t(s, 3);
    const e = this.c.expo ?? 2.35;
    const r = Math.pow(Math.pow(Math.abs(co) / w, e) + Math.pow(Math.abs(se) / h, e), -1 / e);
    const f = Math.asin(se) / G;
    let d = 0;
    for (const q of this.c.relevos) d += q.a * Math.exp(-((s - q.s) ** 2) / (2 * q.ds * q.ds) - ((f - q.f) ** 2) / (2 * q.df * q.df));
    return c.addScaledVector(B, co * (r + d)).addScaledVector(N, se * (r + d));
  }
  quadro(s: number, ang: number) {
    const e = 0.004;
    const p = this.ponto(s, ang);
    const ds = this.ponto(s + e, ang).sub(this.ponto(Math.max(0, s - e), ang)).normalize();
    const da = this.ponto(s, ang + 0.01).sub(this.ponto(s, ang - 0.01)).normalize();
    const n = new THREE.Vector3().crossVectors(da, ds).normalize();
    const u = Math.min(1, Math.max(0, s / this.L));
    if (n.dot(p.clone().sub(this.curva.getPointAt(u))) < 0) n.negate();
    return { p, n, cauda: ds };
  }
  malha(s0: number, s1: number, cor: (s: number, f: number) => THREE.Color, ns = 220, na = 120) {
    const pos: number[] = [],
      col: number[] = [],
      idx: number[] = [];
    for (let i = 0; i <= ns; i++)
      for (let j = 0; j <= na; j++) {
        const s = s0 + ((s1 - s0) * i) / ns,
          a = (j / na) * Math.PI * 2;
        const p = this.ponto(s, a);
        pos.push(p.x, p.y, p.z);
        const c = cor(s, Math.asin(Math.sin(a)) / G);
        col.push(c.r, c.g, c.b);
        if (i < ns && j < na) {
          const q = i * (na + 1) + j;
          idx.push(q, q + na + 1, q + 1, q + 1, q + na + 1, q + na + 2);
        }
      }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
    g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3));
    g.setIndex(idx);
    g.computeVertexNormals();
    return g;
  }
}

// ---------- uma escama grossa: escudo pontudo, abaulado, com quilha; base e bordas douradas ----------
export function geoEscama(ouro = "#b8660a", ponta = 1): THREE.BufferGeometry {
  const NX = 10,
    NY = 12;
  const pos: number[] = [],
    col: number[] = [],
    idx: number[] = [];
  const au = new THREE.Color(ouro);
  for (let j = 0; j <= NY; j++) {
    const y = j / NY;
    // contorno: alarga rápido, barriga em 40%, fecha em ponta
    const w = 0.56 * Math.pow(Math.sin(Math.PI * Math.min(1, 0.12 + 0.88 * Math.pow(y, 0.82))), 0.72) * (y > 0.5 ? 1 - 0.22 * ponta * ((y - 0.5) / 0.5) : 1) + (j === NY ? 0 : 0.012);
    for (let i = 0; i <= NX; i++) {
      const x = (i / NX) * 2 - 1;
      const ax = Math.abs(x);
      const cup = Math.sqrt(Math.max(0, 1 - Math.pow(ax, 2.6)));
      const alt = 0.2 * Math.sin(Math.PI * Math.min(1, 0.2 + y * 0.74)) + 0.06;
      const quilha = 0.05 * Math.max(0, 1 - ax * 3.2) * Math.sin(Math.PI * Math.min(1, y * 1.05));
      const beira = ax > 0.99 || j === NY ? -0.1 : 0; // saia: dá espessura
      pos.push(x * w, y, cup * alt + quilha + beira + 0.12 * y * y);
      const borda = Math.max(THREE.MathUtils.smoothstep(ax, 0.66, 0.92), 1 - THREE.MathUtils.smoothstep(y, 0.12, 0.42), THREE.MathUtils.smoothstep(y, 0.84, 0.97) * 0.85);
      const sombra = 0.3 + 0.7 * THREE.MathUtils.smoothstep(y, 0.1, 0.55);
      col.push(...[1, 1, 1].map((v, k) => (v + ([au.r, au.g, au.b][k] - v) * borda) * sombra));
      if (j < NY && i < NX) {
        const q = j * (NX + 1) + i;
        idx.push(q, q + 1, q + NX + 1, q + 1, q + NX + 2, q + NX + 1);
      }
    }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3));
  g.setIndex(idx);
  g.computeVertexNormals();
  return g;
}
// lâmina da juba: comprida, com vinco no meio e filete dourado na borda
export function geoLamina(ouro = "#b06a0c"): THREE.BufferGeometry {
  const NX = 8,
    NY = 20;
  const pos: number[] = [],
    col: number[] = [],
    idx: number[] = [];
  const au = new THREE.Color(ouro);
  for (let j = 0; j <= NY; j++) {
    const y = j / NY;
    const w = 0.5 * Math.pow(Math.sin(Math.PI * Math.min(1, 0.1 + 0.9 * Math.pow(y, 0.7))), 0.8) + (j === NY ? 0 : 0.01);
    for (let i = 0; i <= NX; i++) {
      const x = (i / NX) * 2 - 1,
        ax = Math.abs(x);
      pos.push(x * w, y, (0.3 * (1 - ax) + 0.1 * Math.sqrt(1 - ax * ax)) * w * 1.4 - (ax > 0.99 ? 0.03 : 0) - 0.1 * y * y);
      const b = Math.max(THREE.MathUtils.smoothstep(ax, 0.6, 0.88), THREE.MathUtils.smoothstep(y, 0.86, 1) * 0.6);
      const s = 0.45 + 0.55 * THREE.MathUtils.smoothstep(y, 0, 0.35);
      col.push(...[1, 1, 1].map((v, k) => (v + ([au.r, au.g, au.b][k] - v) * b) * s));
      if (j < NY && i < NX) {
        const q = j * (NX + 1) + i;
        idx.push(q, q + 1, q + NX + 1, q + 1, q + NX + 2, q + NX + 1);
      }
    }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3));
  g.setIndex(idx);
  g.computeVertexNormals();
  return g;
}

export type Peca = { m: THREE.Matrix4; c: THREE.Color };
export function peca(p: THREE.Vector3, dir: THREE.Vector3, n: THREE.Vector3, w: number, l: number, h: number, c: THREE.Color): Peca {
  const Y = dir.clone().normalize();
  const Z = n.clone().addScaledVector(Y, -n.dot(Y)).normalize();
  const X = new THREE.Vector3().crossVectors(Y, Z);
  return { m: new THREE.Matrix4().makeBasis(X.multiplyScalar(w), Y.multiplyScalar(l), Z.multiplyScalar(h)).setPosition(p), c };
}
// fileiras alternadas de escamas em volta do corpo
export function fileiras(o: { sup: Superficie; s0: number; s1: number; tam: (s: number) => number; escala?: (s: number, f: number) => number; pula?: (s: number, f: number) => boolean; cor: (s: number, f: number, k: number) => THREE.Color; levanta?: number; seed?: number }): Peca[] {
  const out: Peca[] = [];
  const r = rng(o.seed ?? 5);
  let s = o.s0,
    fila = 0;
  while (s < o.s1) {
    const t = o.tam(s);
    // comprimento de arco da seção → passo igual em metros
    const N = 160;
    const pts = Array.from({ length: N + 1 }, (_, i) => o.sup.ponto(s, Math.PI / 2 + (i / N) * Math.PI * 2));
    const ac = [0];
    for (let i = 1; i <= N; i++) ac.push(ac[i - 1] + pts[i].distanceTo(pts[i - 1]));
    const n = Math.max(8, Math.round(ac[N] / (t * 0.86) / 2) * 2);
    let k = 0;
    for (let i = 0; i < n; i++) {
      const alvo = (((i + (fila % 2) * 0.5) / n) * ac[N]) % ac[N];
      while (k < N && ac[k + 1] < alvo) k++;
      const a = Math.PI / 2 + ((k + (alvo - ac[k]) / (ac[k + 1] - ac[k] || 1)) / N) * Math.PI * 2;
      const f = Math.asin(Math.sin(a)) / G;
      const kk = r();
      if (o.pula?.(s, f)) continue;
      const q = o.sup.quadro(s, a);
      const e = (o.escala?.(s, f) ?? 1) * (0.94 + r() * 0.12);
      const lev = (o.levanta ?? 0.2) + (r() - 0.5) * 0.1;
      const dir = q.cauda.clone().multiplyScalar(Math.cos(lev)).addScaledVector(q.n, Math.sin(lev));
      dir.applyAxisAngle(q.n, (r() - 0.5) * 0.12);
      out.push(peca(q.p.clone().addScaledVector(q.n, -t * 0.06).addScaledVector(q.cauda, -t * 0.4), dir, q.n, t * 1.18 * e, t * 1.55 * e, t * 1.35 * e, o.cor(s, f, kk)));
    }
    s += t * 0.68;
    fila++;
  }
  return out;
}
export const Pecas: React.FC<{ g: THREE.BufferGeometry; m: THREE.Material; lista: Peca[] }> = ({ g, m, lista }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  useLayoutEffect(() => {
    const im = ref.current!;
    lista.forEach((q, i) => {
      im.setMatrixAt(i, q.m);
      im.setColorAt(i, q.c);
    });
    im.instanceMatrix.needsUpdate = true;
    if (im.instanceColor) im.instanceColor.needsUpdate = true;
  }, [lista]);
  return <instancedMesh ref={ref} args={[g, m, lista.length]} castShadow receiveShadow frustumCulled={false} />;
};
export const useUma = <T,>(f: () => T) => useMemo(f, []);
