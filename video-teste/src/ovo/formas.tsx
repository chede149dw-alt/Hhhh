// Peças de escultura das feras grandes: esfera esculpida, tubos por curva, tentáculos, penas com gradiente.
import * as THREE from "three";
import React, { useLayoutEffect, useMemo, useRef } from "react";
import type { V3 } from "../bussola/lib/util";

// ---------- esfera esculpida: soma de "empurrões" gaussianos (positivo = sai, negativo = entra) ----------
export type Empurrao = { d: V3; a: number; s: number; cor?: number }; // direção, altura, largura, escurecimento
const cacheEsc = new Map<string, THREE.BufferGeometry>();
export function esculpe(chave: string, esc: V3, emps: Empurrao[], seg = 96): THREE.BufferGeometry {
  if (cacheEsc.has(chave)) return cacheEsc.get(chave)!;
  const g = new THREE.SphereGeometry(1, seg, Math.round(seg * 0.75));
  const p = g.getAttribute("position");
  const cols: number[] = [];
  const v = new THREE.Vector3();
  const dirs = emps.map((e) => new THREE.Vector3(...e.d).normalize());
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i).normalize();
    let r = 1;
    let c = 1;
    emps.forEach((e, k) => {
      const w = Math.exp(-v.distanceToSquared(dirs[k]) / (2 * e.s * e.s));
      r += e.a * w;
      if (e.cor) c *= 1 - e.cor * w;
    });
    // porosidade leve de osso
    r += 0.006 * Math.sin(v.x * 23 + v.y * 17) * Math.sin(v.z * 19 - v.y * 13);
    p.setXYZ(i, v.x * r * esc[0], v.y * r * esc[1], v.z * r * esc[2]);
    cols.push(c, c, Math.min(1, c * 1.04));
  }
  g.setAttribute("color", new THREE.Float32BufferAttribute(cols, 3));
  g.computeVertexNormals();
  cacheEsc.set(chave, g);
  return g;
}

// ---------- tubo afunilado ao longo de uma curva ----------
const cacheTubo = new Map<string, THREE.BufferGeometry>();
export function tubo(pts: V3[], raio: (u: number) => number, chave: string, seg = 40, rad = 10): THREE.BufferGeometry {
  if (cacheTubo.has(chave)) return cacheTubo.get(chave)!;
  const curva = new THREE.CatmullRomCurve3(pts.map((q) => new THREE.Vector3(...q)));
  const g = new THREE.TubeGeometry(curva, seg, 1, rad, false);
  const p = g.getAttribute("position");
  const c = new THREE.Vector3();
  const v = new THREE.Vector3();
  for (let i = 0; i <= seg; i++) {
    curva.getPointAt(i / seg, c);
    const r = raio(i / seg);
    for (let j = 0; j <= rad; j++) {
      const k = i * (rad + 1) + j;
      v.fromBufferAttribute(p, k).sub(c).multiplyScalar(r).add(c);
      p.setXYZ(k, v.x, v.y, v.z);
    }
  }
  g.computeVertexNormals();
  cacheTubo.set(chave, g);
  return g;
}

// ---------- tentáculo que ondula (corrente de cilindros afunilados com juntas redondas) ----------
export const Tentaculo: React.FC<{ comp: number; larg: number; t: number; fase: number; curva?: number; m: THREE.Material; ponta: THREE.Material; n?: number }> = ({ comp, larg, t, fase, curva = 0.18, m, ponta, n = 11 }) => {
  const L = comp / n;
  const seg = (i: number): React.ReactNode => {
    if (i >= n) return null;
    const r0 = larg * Math.pow(1 - i / n, 0.8);
    const r1 = larg * Math.pow(1 - (i + 1) / n, 0.8) + 0.004;
    const k = i / n;
    return (
      <group rotation={[curva * (0.4 + k * 1.2) + Math.sin(t * 2.1 + fase + i * 0.55) * 0.13 * (0.3 + k), 0, Math.sin(t * 1.6 + fase * 1.7 + i * 0.5) * 0.12 * (0.3 + k)]}>
        <mesh position={[0, L / 2, 0]} material={i > n - 4 ? ponta : m} castShadow>
          <cylinderGeometry args={[r1, r0, L * 1.06, 9, 1]} />
        </mesh>
        <mesh material={i > n - 4 ? ponta : m} scale={r0}>
          <sphereGeometry args={[1, 9, 7]} />
        </mesh>
        <group position={[0, L, 0]}>{seg(i + 1)}</group>
      </group>
    );
  };
  return <>{seg(0)}</>;
};

// ---------- penas grandes: grade com nervura central e gradiente de cor da base à ponta ----------
export type Faixa = [number, string][]; // [posição 0..1, cor]
export function geoPena(faixas: Faixa, forma: "larga" | "lamina" = "larga"): THREE.BufferGeometry {
  const NX = 6,
    NY = 18;
  const pos: number[] = [],
    cols: number[] = [],
    idx: number[] = [];
  const cs = faixas.map(([u, c]) => [u, new THREE.Color(c)] as [number, THREE.Color]);
  const cor = (u: number) => {
    for (let i = 1; i < cs.length; i++) if (u <= cs[i][0]) return cs[i - 1][1].clone().lerp(cs[i][1], (u - cs[i - 1][0]) / (cs[i][0] - cs[i - 1][0]));
    return cs[cs.length - 1][1].clone();
  };
  for (let j = 0; j <= NY; j++) {
    const y = j / NY;
    const w = forma === "larga" ? 0.5 * Math.pow(Math.sin(Math.PI * Math.min(1, 0.16 + y * 0.84)), 0.55) * (y > 0.82 ? Math.sqrt(Math.max(0, 1 - Math.pow((y - 0.82) / 0.18, 2))) * 0.9 + 0.02 : 1) : 0.5 * Math.pow(1 - y, 0.75) * (0.55 + 0.45 * Math.min(1, y * 5));
    for (let i = 0; i <= NX; i++) {
      const x = (i / NX) * 2 - 1;
      // barbas: borda levemente serrilhada; curvatura em telha
      const serr = 1 - 0.07 * Math.abs(x) * ((j % 2) as number);
      pos.push(x * w * serr, y, -0.16 * x * x * w * 2 + 0.1 * y * y);
      const c = cor(y);
      const nerv = Math.abs(x) < 0.1 ? 1.35 : 1 - 0.3 * Math.abs(x) - 0.06 * (j % 2);
      cols.push(c.r * nerv, c.g * nerv, c.b * nerv);
    }
  }
  for (let j = 0; j < NY; j++)
    for (let i = 0; i < NX; i++) {
      const a = j * (NX + 1) + i;
      idx.push(a, a + 1, a + NX + 1, a + 1, a + NX + 2, a + NX + 1);
    }
  const g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute("color", new THREE.Float32BufferAttribute(cols, 3));
  g.setIndex(idx);
  g.computeVertexNormals();
  return g;
}
// material com luz própria na cor de cada vértice (mantém sombra e relevo)
export function matLuz(i: number, rough = 0.45): THREE.MeshStandardMaterial {
  const m = new THREE.MeshStandardMaterial({ vertexColors: true, side: THREE.DoubleSide, roughness: rough, emissive: new THREE.Color("#ffffff"), emissiveIntensity: i });
  m.onBeforeCompile = (s) => {
    s.fragmentShader = s.fragmentShader.replace("#include <emissivemap_fragment>", "#include <emissivemap_fragment>\n  totalEmissiveRadiance *= vColor.rgb;");
  };
  m.customProgramCacheKey = () => "luz-vcolor";
  return m;
}
// lista de penas instanciadas: raiz, direção, normal, largura, comprimento
export type PenaI = { p: THREE.Vector3; d: THREE.Vector3; n: THREE.Vector3; w: number; l: number; c?: number };
export const Penas: React.FC<{ g: THREE.BufferGeometry; m: THREE.Material; lista: PenaI[] }> = ({ g, m, lista }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  const mats = useMemo(
    () =>
      lista.map((q) => {
        const Y = q.d.clone().normalize();
        const Z = q.n.clone().addScaledVector(Y, -q.n.dot(Y)).normalize();
        const X = new THREE.Vector3().crossVectors(Y, Z);
        return new THREE.Matrix4().makeBasis(X.multiplyScalar(q.w), Y.multiplyScalar(q.l), Z.multiplyScalar(q.l)).setPosition(q.p);
      }),
    [lista]
  );
  useLayoutEffect(() => {
    const im = ref.current!;
    const c = new THREE.Color();
    mats.forEach((q, i) => {
      im.setMatrixAt(i, q);
      im.setColorAt(i, c.setScalar(lista[i].c ?? 1));
    });
    im.instanceMatrix.needsUpdate = true;
    if (im.instanceColor) im.instanceColor.needsUpdate = true;
  }, [mats, lista]);
  return <instancedMesh ref={ref} args={[g, m, lista.length]} castShadow receiveShadow frustumCulled={false} />;
};
