// Revestimento instanciado (estilo da referência 4): milhares de escamas, penas ou fios de pelo
// orientados na superfície de elipsoides, deitados no sentido do "fluxo" do corpo.
import * as THREE from "three";
import React, { useLayoutEffect, useMemo, useRef } from "react";
import { rng, V3 } from "../bussola/lib/util";

export type Tipo = "escama" | "pena" | "pelo" | "espinho";
export type Parte = { c: V3; r: V3; rot?: V3; fluxo?: V3; n?: number; tam?: number; comp?: number; inclina?: number; filtro?: (u: THREE.Vector3) => boolean };

// geometria de uma peça: nasce na origem e cresce em +Y; face para +Z; vértices com cor (base escura → ponta clara)
const geoCache = new Map<Tipo, THREE.BufferGeometry>();
function geoPeca(tipo: Tipo): THREE.BufferGeometry {
  if (geoCache.has(tipo)) return geoCache.get(tipo)!;
  let g: THREE.BufferGeometry;
  if (tipo === "pelo") {
    // fio: lâmina estreita e afunilada, levemente curvada, com dois lados
    const shape = new THREE.Shape();
    shape.moveTo(-0.5, 0);
    shape.quadraticCurveTo(-0.35, 0.55, 0, 1);
    shape.quadraticCurveTo(0.35, 0.55, 0.5, 0);
    shape.closePath();
    g = new THREE.ShapeGeometry(shape, 4);
  } else if (tipo === "espinho") {
    g = new THREE.ConeGeometry(0.5, 1, 5, 1);
    g.translate(0, 0.5, 0);
  } else {
    // escama/pena: folha pontuda (pena é mais comprida e estreita, ajustado na escala)
    const shape = new THREE.Shape();
    shape.moveTo(0, -0.05);
    shape.bezierCurveTo(0.62, 0.1, 0.55, 0.62, 0, 1);
    shape.bezierCurveTo(-0.55, 0.62, -0.62, 0.1, 0, -0.05);
    g = new THREE.ShapeGeometry(shape, 6);
  }
  const p = g.getAttribute("position");
  const cols: number[] = [];
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i),
      y = p.getY(i);
    if (tipo !== "espinho") {
      // curva: bordas para baixo, ponta levantada (cada peça pega luz diferente)
      p.setZ(i, -0.28 * x * x + 0.12 * y * y + (tipo === "pena" ? -0.08 * Math.abs(x) : 0));
    }
    const k = tipo === "espinho" ? 0.75 + 0.35 * y : 0.55 + 0.5 * Math.min(1, y) - 0.15 * Math.abs(x);
    cols.push(k, k, k);
  }
  g.setAttribute("color", new THREE.Float32BufferAttribute(cols, 3));
  g.computeVertexNormals();
  geoCache.set(tipo, g);
  return g;
}

// pontos quase uniformes na esfera (Fibonacci) com tremido
function pontos(n: number, seed: number): THREE.Vector3[] {
  const r = rng(seed);
  const out: THREE.Vector3[] = [];
  const ga = Math.PI * (3 - Math.sqrt(5));
  for (let i = 0; i < n; i++) {
    const y = 1 - ((i + 0.5) / n) * 2;
    const rad = Math.sqrt(1 - y * y);
    const th = i * ga + (r() - 0.5) * 0.6;
    const yy = y + (r() - 0.5) * (1.6 / n);
    out.push(new THREE.Vector3(Math.cos(th) * rad, yy, Math.sin(th) * rad).normalize());
  }
  return out;
}

export type Props = {
  tipo: Tipo;
  partes: Parte[];
  cor: (p: THREE.Vector3, nrm: THREE.Vector3, k: number) => THREE.Color | string; // k: aleatório 0..1
  tam?: number; // largura da peça (m)
  comp?: number; // comprimento da peça (m)
  inclina?: number; // quanto a peça levanta da superfície (0 = deitada)
  fluxo?: V3; // para onde as peças apontam (direção no espaço do corpo)
  seed?: number;
  densidade?: number; // peças por m² (se a parte não diz n)
  rough?: number;
  emissivo?: string;
  emissivoI?: number;
  metal?: number;
  sombra?: boolean;
};
export const Revestimento: React.FC<Props> = ({ tipo, partes, cor, tam = 0.05, comp, inclina = 0.25, fluxo = [0, 0, -1], seed = 1, densidade = 2500, rough = 0.6, emissivo, emissivoI = 1, metal = 0, sombra = true }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  const dados = useMemo(() => {
    const mats: THREE.Matrix4[] = [];
    const cols: THREE.Color[] = [];
    const r = rng(seed * 7 + 3);
    const e = new THREE.Euler(),
      q = new THREE.Quaternion(),
      m = new THREE.Matrix4(),
      basis = new THREE.Matrix4();
    partes.forEach((pt, pi) => {
      const [a, b, c] = pt.r;
      const area = 4 * Math.PI * Math.pow((Math.pow(a * b, 1.6) + Math.pow(a * c, 1.6) + Math.pow(b * c, 1.6)) / 3, 1 / 1.6);
      const n = pt.n ?? Math.max(12, Math.round(area * densidade));
      const tw = pt.tam ?? tam;
      const tl = pt.comp ?? comp ?? tw * (tipo === "pena" ? 2.2 : tipo === "pelo" ? 3.2 : 1.25);
      const inc = pt.inclina ?? inclina;
      e.set(...(pt.rot ?? [0, 0, 0]));
      q.setFromEuler(e);
      const fl = new THREE.Vector3(...(pt.fluxo ?? fluxo)).normalize();
      const pts = pontos(n, seed * 31 + pi * 17);
      for (const u of pts) {
        if (pt.filtro && !pt.filtro(u)) continue;
        const pos = new THREE.Vector3(u.x * a, u.y * b, u.z * c).applyQuaternion(q).add(new THREE.Vector3(...pt.c));
        const nrm = new THREE.Vector3(u.x / a, u.y / b, u.z / c).normalize().applyQuaternion(q);
        let t = fl.clone().addScaledVector(nrm, -fl.dot(nrm));
        if (t.lengthSq() < 1e-4) t = new THREE.Vector3(1, 0, 0).addScaledVector(nrm, -nrm.x);
        t.normalize();
        const ang = inc + (r() - 0.5) * 0.25;
        const Y = t.clone().multiplyScalar(Math.cos(ang)).addScaledVector(nrm, Math.sin(ang)).normalize();
        // leve giro aleatório em volta da normal
        Y.applyAxisAngle(nrm, (r() - 0.5) * (tipo === "pelo" ? 0.7 : 0.35));
        const Z = nrm.clone().addScaledVector(Y, -nrm.dot(Y)).normalize();
        const X = new THREE.Vector3().crossVectors(Y, Z).normalize();
        const k = 0.8 + r() * 0.4;
        basis.makeBasis(X.multiplyScalar(tw * k), Y.multiplyScalar(tl * k), Z.multiplyScalar(tw * k));
        // a base fica um pouco para dentro da superfície (sem frestas)
        const base = pos.clone().addScaledVector(nrm, -tw * 0.12);
        m.copy(basis).setPosition(base);
        mats.push(m.clone());
        const cc = cor(pos, nrm, r());
        cols.push(typeof cc === "string" ? new THREE.Color(cc) : cc);
      }
    });
    return { mats, cols };
  }, [partes, cor, tam, comp, inclina, fluxo, seed, densidade, tipo]);
  const mat = useMemo(
    () =>
      new THREE.MeshStandardMaterial({
        vertexColors: true,
        roughness: rough,
        metalness: metal,
        side: tipo === "pelo" || tipo === "pena" ? THREE.DoubleSide : THREE.FrontSide,
        emissive: new THREE.Color(emissivo ?? "#000"),
        emissiveIntensity: emissivo ? emissivoI : 0,
      }),
    [rough, metal, tipo, emissivo, emissivoI]
  );
  useLayoutEffect(() => {
    const im = ref.current!;
    dados.mats.forEach((m, i) => im.setMatrixAt(i, m));
    dados.cols.forEach((c, i) => im.setColorAt(i, c));
    im.instanceMatrix.needsUpdate = true;
    if (im.instanceColor) im.instanceColor.needsUpdate = true;
  }, [dados]);
  return <instancedMesh key={dados.mats.length} ref={ref} args={[geoPeca(tipo), mat, dados.mats.length]} castShadow={sombra} receiveShadow />;
};
