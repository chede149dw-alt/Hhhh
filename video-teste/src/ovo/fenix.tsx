// Fênix de gelo: pose heráldica (peito para +z, asas abertas no plano vertical), penas em camadas como as
// escamas do dragão da referência, bico dourado em gancho, crista de lâminas e cauda longa com "olhos".
// Tamanho: cabeça em y≈0,72, envergadura ≈ 3,6, cauda até y≈-1,3 (vezes a escala). Frente +z.
import * as THREE from "three";
import React, { useLayoutEffect, useMemo, useRef } from "react";
import { canvasTex } from "../bussola/lib/tex";
import { rng, V3, lerp } from "../bussola/lib/util";
import { Revestimento, Parte } from "./pelagem";
import { tubo, geoPena, matLuz, Penas, PenaI } from "./formas";

const PI = Math.PI;
const vec = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const S = (o: THREE.MeshStandardMaterialParameters) => new THREE.MeshStandardMaterial(o);
let _m: { ouro: THREE.MeshStandardMaterial; base: THREE.MeshStandardMaterial; olho: THREE.MeshStandardMaterial; escuro: THREE.MeshStandardMaterial } | null = null;
const mats = () =>
  (_m ??= {
    ouro: S({ color: "#f2b23a", metalness: 0.55, roughness: 0.28, emissive: new THREE.Color("#a85a08"), emissiveIntensity: 0.45 }),
    base: S({ color: "#2f7fb8", roughness: 0.7 }),
    olho: S({ color: "#fff6d8", emissive: new THREE.Color("#ffd25a"), emissiveIntensity: 3 }),
    escuro: S({ color: "#0d2742", roughness: 0.6 }),
  });
const E: React.FC<{ p: V3; s: V3 | number; m: THREE.Material; r?: V3 }> = ({ p, s, m, r }) => (
  <mesh position={p} rotation={r} scale={typeof s === "number" ? [s, s, s] : s} material={m} castShadow receiveShadow>
    <sphereGeometry args={[1, 20, 14]} />
  </mesh>
);
// ---------- corpo e pescoço em S ----------
const CORPO: Parte[] = [
  { c: [0, 0.05, -0.02], r: [0.13, 0.24, 0.13], rot: [-0.15, 0, 0], fluxo: [0, -1, 0] },
  { c: [0, 0.2, 0.03], r: [0.165, 0.18, 0.15], fluxo: [0, -1, 0] },
  { c: [0, 0.36, 0.03], r: [0.105, 0.13, 0.1], rot: [-0.2, 0, 0], fluxo: [0, -1, 0], tam: 0.036, comp: 0.06 },
  { c: [0, 0.48, 0.0], r: [0.078, 0.11, 0.078], rot: [0.1, 0, 0], fluxo: [0, -1, -0.1], tam: 0.03, comp: 0.052 },
  { c: [0, 0.59, 0.03], r: [0.068, 0.09, 0.07], rot: [0.5, 0, 0], fluxo: [0, -1, -0.4], tam: 0.026, comp: 0.045 },
];
const CABECA: Parte[] = [{ c: [0, 0, 0], r: [0.078, 0.072, 0.1], fluxo: [0, 0.15, -1], tam: 0.022, comp: 0.045, filtro: (u) => u.z < 0.86 }];
const C = (h: string) => new THREE.Color(h);
const corCorpo = (p: THREE.Vector3, n: THREE.Vector3, k: number) => {
  // peito claro, flancos turquesa, barriga azul profundo, colar dourado
  if (p.y > 0.285 && p.y < 0.335 && n.z > -0.2) return C("#ffb52e").multiplyScalar(1.5 + k * 0.7);
  const frente = Math.max(0, n.z);
  const u = Math.min(1, Math.max(0, (p.y + 0.2) / 0.55));
  const c = C("#1552a8").lerp(C("#38c6ea"), u).lerp(C("#f0fcff"), frente * 0.75 * u);
  return c.multiplyScalar(0.78 + k * 0.42);
};
const corCab = (p: THREE.Vector3, n: THREE.Vector3, k: number) => C(n.y > 0.4 ? "#4fc4ea" : "#eafaff").multiplyScalar(0.82 + k * 0.32);

// ---------- asas ----------
// braço da asa: ombro → cotovelo → punho → ponta
const BRACO: V3[] = [
  [0.1, 0.27, -0.02],
  [0.42, 0.5, -0.05],
  [0.86, 0.66, -0.04],
  [1.2, 0.62, -0.01],
];
const curvaAsa = new THREE.CatmullRomCurve3(BRACO.map((q) => vec(...q)));
const dirPena = (u: number, abre = 0) => {
  // leque: perto do corpo aponta para baixo; na ponta aponta para fora e um pouco para cima
  const a = lerp(-1.72, 0.12, Math.pow(u, 1.25)) + abre;
  return vec(Math.cos(a), Math.sin(a), 0);
};
const G = () => ({
  prim: geoPena([[0, "#f4fdff"], [0.3, "#7fe2ff"], [0.6, "#2f9bf0"], [0.82, "#6a5cf0"], [0.93, "#c98aff"], [1, "#ffe2a0"]]),
  sec: geoPena([[0, "#ffffff"], [0.45, "#9beaff"], [0.85, "#39b4f0"], [1, "#a6fff0"]]),
  cob: geoPena([[0, "#dff8ff"], [0.55, "#ffffff"], [0.9, "#a8ecff"], [1, "#ffdf8a"]]),
  crista: geoPena([[0, "#ffffff"], [0.4, "#6fdcff"], [0.8, "#4a6cf0"], [1, "#ffd87a"]], "lamina"),
});
let _g: ReturnType<typeof G> | null = null;
const geos = () => (_g ??= G());
const LISTAS = (() => {
  const r = rng(29);
  const n = vec(0, 0, 1);
  const linha = (N: number, u0: number, u1: number, comp: (u: number) => number, w: number, z: number, desce: number, abre = 0): PenaI[] =>
    Array.from({ length: N }, (_, i) => {
      const u = lerp(u0, u1, i / (N - 1));
      const p = curvaAsa.getPointAt(u);
      const d = dirPena(u, abre + (r() - 0.5) * 0.04);
      p.addScaledVector(d, desce).add(vec(0, 0, z + (i % 2) * 0.004 + i * 0.0006));
      const nn = n.clone().add(vec((r() - 0.5) * 0.12, 0.05, 0));
      return { p, d, n: nn, w: w * (0.94 + r() * 0.12), l: comp(u) * (0.96 + r() * 0.08), c: 0.88 + r() * 0.24 };
    });
  return {
    prim: linha(26, 0.04, 1, (u) => 0.5 + 0.5 * Math.pow(u, 0.9) - (u > 0.93 ? 0.12 : 0), 0.135, -0.05, 0.02),
    sec: linha(28, 0.02, 0.99, (u) => 0.34 + 0.2 * u, 0.105, -0.028, 0.01, 0.03),
    cob: [...linha(30, 0.02, 0.99, (u) => 0.21 + 0.07 * u, 0.082, -0.008, 0.0, 0.05), ...linha(38, 0.0, 1, () => 0.14, 0.066, 0.016, -0.03, 0.08), ...linha(44, 0.0, 1, () => 0.09, 0.052, 0.034, -0.05, 0.12), ...linha(46, 0.0, 1, () => 0.06, 0.044, 0.045, -0.05, 0.5)],
  };
})();
const Asa: React.FC<{ s: number; ang: number; varre: number; mL: THREE.Material; mC: THREE.Material }> = ({ s, ang, varre, mL, mC }) => {
  const g = geos();
  return (
    <group scale={[s, 1, 1]}>
      <group position={[0.1, 0.27, 0]} rotation={[0, varre, ang]}>
        <group position={[-0.1, -0.27, 0]}>
          <mesh geometry={tubo(BRACO, (u) => 0.024 * (1 - u) + 0.012, "fx-braco", 30, 10)} material={mats().base} castShadow />
          <Penas g={g.prim} m={mL} lista={LISTAS.prim} />
          <Penas g={g.sec} m={mL} lista={LISTAS.sec} />
          <Penas g={g.cob} m={mC} lista={LISTAS.cob} />
        </group>
      </group>
    </group>
  );
};
// ---------- cauda: fitas que ondulam, com um "olho" na ponta ----------
const tOlho = () =>
  canvasTex("fx-olho", 256, 256, (ctx, w, h) => {
    ctx.clearRect(0, 0, w, h);
    const disco = (r: number, ry: number, c: string) => {
      ctx.fillStyle = c;
      ctx.beginPath();
      ctx.ellipse(w / 2, h / 2, r, ry, 0, 0, 7);
      ctx.fill();
    };
    disco(112, 122, "#3fb8ff");
    disco(92, 100, "#c8f8ff");
    disco(74, 82, "#ffc24a");
    disco(52, 58, "#2a4ad8");
    disco(30, 34, "#0c1650");
    disco(10, 11, "#ffffff");
  });
const Fita: React.FC<{ x: number; comp: number; w: number; t: number; fase: number; m: THREE.Material; mO: THREE.Material; z: number }> = ({ x, comp, w, t, fase, m, mO, z }) => {
  const NY = 26;
  const ref = useRef<THREE.Mesh>(null);
  const g = useMemo(() => {
    const pos: number[] = [],
      cols: number[] = [],
      idx: number[] = [];
    const a = [C("#eafcff"), C("#59ccf5"), C("#2f7ce8"), C("#7a62f0")];
    for (let j = 0; j <= NY; j++)
      for (let i = 0; i <= 4; i++) {
        const u = j / NY;
        const k = Math.min(2.999, u * 3);
        const c = a[Math.floor(k)].clone().lerp(a[Math.floor(k) + 1], k % 1);
        const f = i === 2 ? 1.4 : i % 4 === 0 ? 0.65 : 0.95;
        pos.push(0, 0, 0);
        cols.push(c.r * f, c.g * f, c.b * f);
        if (j < NY && i < 4) {
          const q = j * 5 + i;
          idx.push(q, q + 1, q + 5, q + 1, q + 6, q + 5);
        }
      }
    const b = new THREE.BufferGeometry();
    b.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
    b.setAttribute("color", new THREE.Float32BufferAttribute(cols, 3));
    b.setIndex(idx);
    return b;
  }, []);
  const eixo = (u: number): V3 => {
    const onda = Math.sin(t * 2.4 + fase - u * 4.2) * 0.09 * u;
    return [x * (0.12 + 1.0 * Math.pow(u, 1.15)) + onda, -0.12 - comp * u + Math.abs(x) * 0.35 * u * u, z - 0.28 * u * u + Math.cos(t * 1.9 + fase - u * 3.5) * 0.06 * u];
  };
  useLayoutEffect(() => {
    const p = g.getAttribute("position") as THREE.BufferAttribute;
    for (let j = 0; j <= NY; j++) {
      const u = j / NY;
      const e = eixo(u);
      const e2 = eixo(Math.min(1, u + 0.02)),
        e1 = eixo(Math.max(0, u - 0.02));
      const dx = e2[0] - e1[0],
        dy = e2[1] - e1[1];
      const L = Math.hypot(dx, dy) || 1;
      const la = w * (0.35 + 0.65 * Math.sin(Math.min(1, u * 1.05) * PI * 0.62 + 0.25)) * (1 - 0.35 * u);
      for (let i = 0; i <= 4; i++) {
        const k = (i / 4 - 0.5) * la * (1 - 0.1 * (j % 2) * (i % 4 === 0 ? 1 : 0));
        p.setXYZ(j * 5 + i, e[0] + (-dy / L) * k, e[1] + (dx / L) * k, e[2] - Math.abs(i - 2) * 0.006);
      }
    }
    p.needsUpdate = true;
    g.computeVertexNormals();
  });
  const f = eixo(1);
  return (
    <>
      <mesh ref={ref} geometry={g} material={m} frustumCulled={false} castShadow />
      <mesh position={[f[0], f[1], f[2] + 0.012]} rotation={[0, 0, x * 0.5]} material={mO}>
        <planeGeometry args={[w * 1.75, w * 2.1]} />
      </mesh>
    </>
  );
};
const FITAS = [-0.62, -0.42, -0.24, -0.08, 0.08, 0.24, 0.42, 0.62].map((x, i) => ({ x, comp: [0.78, 0.98, 1.12, 1.24, 1.2, 1.08, 0.94, 0.76][i], fase: i * 1.3, z: -0.06 - (i % 2) * 0.025 }));
const CRISTA = Array.from({ length: 9 }, (_, i) => ({ a: -0.5 + (i / 8) * 1.0, l: 0.2 + 0.2 * Math.sin((i / 8) * PI) + (i % 2) * 0.05 }));
const tAura = () =>
  canvasTex("fx-aura", 256, 256, (ctx, w, h) => {
    const g = ctx.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2);
    g.addColorStop(0, "rgba(150,230,255,0.75)");
    g.addColorStop(0.35, "rgba(80,150,255,0.28)");
    g.addColorStop(1, "rgba(60,60,200,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
  });
export const Fenix: React.FC<{ t: number; bate?: number; brilho?: number; bico?: number; olha?: number; escala?: number }> = ({ t, bate = 0, brilho = 1, bico = 0, olha = 0.15, escala = 1 }) => {
  const M = mats();
  const g = geos();
  const mm = useMemo(
    () => ({
      luz: matLuz(0.75),
      cob: matLuz(0.32),
      olho: new THREE.MeshStandardMaterial({ map: tOlho(), emissiveMap: tOlho(), emissive: new THREE.Color("#ffffff"), emissiveIntensity: 0.7, transparent: true, alphaTest: 0.4, side: THREE.DoubleSide }),
      aura: new THREE.MeshBasicMaterial({ map: tAura(), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }),
    }),
    []
  );
  mm.luz.emissiveIntensity = 0.72 * brilho;
  mm.cob.emissiveIntensity = 0.32 * brilho;
  mm.aura.opacity = 0.42 * brilho;
  const ang = Math.sin(bate) * 0.5 - 0.02;
  const varre = -Math.cos(bate) * 0.12 - 0.08;
  return (
    <group>
      <mesh position={[0, 0.15, -0.5]} material={mm.aura} renderOrder={-1}>
        <planeGeometry args={[3.4, 3.4]} />
      </mesh>
      {FITAS.map((f, i) => (
        <Fita key={i} x={f.x} comp={f.comp} w={0.115} t={t} fase={f.fase} z={f.z} m={mm.luz} mO={mm.olho} />
      ))}
      <Asa s={1} ang={ang} varre={varre} mL={mm.luz} mC={mm.cob} />
      <Asa s={-1} ang={ang} varre={varre} mL={mm.luz} mC={mm.cob} />
      {CORPO.map((q, i) => (
        <E key={i} p={q.c} s={[q.r[0] * 0.95, q.r[1] * 0.95, q.r[2] * 0.95]} r={q.rot} m={M.base} />
      ))}
      <Revestimento tipo="escama" partes={CORPO} cor={corCorpo} tam={0.046} comp={0.078} inclina={0.2} densidade={2300} seed={15} rough={0.34} metal={0.12} emissivo="#2a6aa8" emissivoI={0.5 * brilho} />
      {/* garras douradas recolhidas */}
      {[-1, 1].map((s) => (
        <group key={s} position={[s * 0.07, -0.17, 0.06]} rotation={[0.5, 0, 0]}>
          <mesh position={[0, -0.05, 0]} material={M.ouro} castShadow>
            <cylinderGeometry args={[0.018, 0.014, 0.12, 7]} />
          </mesh>
          {[-1, 0, 1].map((k) => (
            <mesh key={k} position={[k * 0.02, -0.12, 0.015]} geometry={tubo([[0, 0.01, 0], [0, -0.03, 0.03], [0, -0.075, 0.03]], (u) => 0.012 * (1 - u) + 0.001, "fx-garra", 10, 6)} rotation={[0, k * 0.5, k * 0.35]} material={M.ouro} />
          ))}
        </group>
      ))}
      {/* cabeça */}
      <group position={[0, 0.69, 0.09]} rotation={[olha, Math.sin(t * 0.9) * 0.08, 0]}>
        <E p={[0, 0, 0]} s={[0.074, 0.068, 0.095]} m={M.base} />
        <Revestimento tipo="escama" partes={CABECA} cor={corCab} densidade={5200} inclina={0.16} seed={16} rough={0.34} emissivo="#2a6aa8" emissivoI={0.25 * brilho} />
        {/* bico em gancho */}
        <mesh geometry={tubo([[0, 0.012, 0.07], [0, 0.016, 0.125], [0, -0.004, 0.172], [0, -0.05, 0.186]], (u) => 0.036 * Math.pow(1 - u, 0.75) + 0.002, "fx-bicoC", 22, 10)} material={M.ouro} castShadow />
        <group position={[0, -0.02, 0.06]} rotation={[bico * 0.6, 0, 0]}>
          <mesh geometry={tubo([[0, -0.004, 0.0], [0, -0.012, 0.05], [0, -0.014, 0.088]], (u) => 0.024 * (1 - u) + 0.002, "fx-bicoB", 14, 9)} material={M.ouro} castShadow />
        </group>
        {[-1, 1].map((s) => (
          <group key={s}>
            {/* olho amendoado, máscara escura e sobrancelha dourada brava */}
            <E p={[s * 0.052, 0.016, 0.058]} s={[0.026, 0.021, 0.024]} r={[0, s * 0.6, s * 0.35]} m={M.escuro} />
            <E p={[s * 0.061, 0.017, 0.069]} s={[0.014, 0.012, 0.012]} r={[0, s * 0.6, s * 0.35]} m={M.olho} />
            <E p={[s * 0.066, 0.017, 0.078]} s={[0.0035, 0.009, 0.004]} m={M.escuro} />
            <mesh geometry={tubo([[s * 0.02, 0.026, 0.092], [s * 0.055, 0.045, 0.072], [s * 0.095, 0.075, 0.015]], (u) => 0.011 * (1 - u) + 0.002, `fx-sob${s}`, 14, 7)} material={M.ouro} castShadow />
          </group>
        ))}
        {CRISTA.map((k, i) => (
          <mesh key={i} geometry={g.crista} position={[Math.sin(k.a) * 0.045, 0.05, -0.02 - (i % 2) * 0.012]} rotation={[-0.5 + Math.sin(t * 2.2 + i) * 0.05, 0, -k.a * 1.15]} scale={[0.07, k.l, k.l]} material={mm.luz} castShadow />
        ))}
      </group>
      <pointLight position={[0.25, 0.55, 0.95]} color="#fff2dc" intensity={2.4 * escala * escala} distance={escala * 3} decay={2} />
    </group>
  );
};
