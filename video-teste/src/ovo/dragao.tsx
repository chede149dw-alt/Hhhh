// Dragão de pérola (treino da técnica da referência 4, desenho próprio): escamas grossas em fileiras, dorso turquesa,
// olho de brasa, juba de lâminas, dois pares de chifres anelados e bigodes que ondulam. Focinho em +z.
import * as THREE from "three";
import React from "react";
import { canvasTex } from "../bussola/lib/tex";
import { rng, V3 } from "../bussola/lib/util";
import { tubo } from "./formas";
import { Superficie, geoEscama, geoLamina, fileiras, peca, Peca, Pecas } from "./escamado";

const G = Math.PI / 180;
const C = (h: string) => new THREE.Color(h);
const vec = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const mis = (a: string, b: string, u: number) => C(a).lerp(C(b), Math.min(1, Math.max(0, u)));

const OLHO = { s: 1.0, f: 24 };
// cabeça + pescoço numa varredura só
const TRONCO = new Superficie({
  espinha: [[0, 0.0, 1.8], [0, 0.07, 1.45], [0, 0.19, 1.0], [0, 0.32, 0.5], [0, 0.34, 0.05], [0, 0.12, -0.42], [0, -0.38, -0.74], [0, -1.05, -0.8], [0, -1.8, -0.55], [0, -2.7, -0.5], [0, -3.6, -0.9]],
  tab: [[0, 0.004, 0.004, 0.004], [0.02, 0.085, 0.065, 0.045], [0.06, 0.145, 0.11, 0.065], [0.16, 0.2, 0.145, 0.08], [0.4, 0.195, 0.14, 0.08], [0.65, 0.2, 0.15, 0.09], [0.9, 0.285, 0.21, 0.12], [1.15, 0.37, 0.27, 0.2], [1.45, 0.37, 0.27, 0.3], [1.8, 0.31, 0.27, 0.31], [2.2, 0.3, 0.29, 0.31], [2.8, 0.35, 0.35, 0.36], [3.6, 0.47, 0.47, 0.48], [4.8, 0.7, 0.7, 0.7]],
  relevos: [
    { s: OLHO.s, f: OLHO.f, a: -0.085, ds: 0.075, df: 13 }, // órbita
    { s: 0.93, f: 52, a: 0.075, ds: 0.1, df: 9 }, // arcada brava
    { s: 1.12, f: 50, a: 0.1, ds: 0.12, df: 11 },
    { s: 1.05, f: -8, a: 0.045, ds: 0.13, df: 11 }, // maçã
    { s: 1.36, f: -20, a: 0.07, ds: 0.15, df: 26 }, // músculo da mandíbula
    { s: 0.5, f: 90, a: 0.04, ds: 0.26, df: 17 }, // dorso do nariz
    { s: 0.55, f: 34, a: -0.03, ds: 0.2, df: 13 }, // vale do focinho
    { s: 0.15, f: 44, a: 0.05, ds: 0.075, df: 24 }, // aba da narina
    { s: 0.12, f: 38, a: -0.12, ds: 0.032, df: 10 }, // narina
    { s: 0.55, f: -14, a: 0.022, ds: 0.35, df: 9 }, // lábio
    { s: 1.3, f: 90, a: -0.03, ds: 0.15, df: 22 },
  ],
});
const MAND = new Superficie({
  espinha: [[0, -0.1, 1.68], [0, -0.15, 1.35], [0, -0.17, 1.0], [0, -0.13, 0.65], [0, -0.02, 0.3]],
  tab: [[0, 0.004, 0.004, 0.004], [0.02, 0.06, 0.03, 0.05], [0.06, 0.1, 0.04, 0.08], [0.25, 0.145, 0.045, 0.1], [0.6, 0.165, 0.05, 0.11], [0.95, 0.24, 0.07, 0.14], [1.25, 0.3, 0.12, 0.2], [1.5, 0.3, 0.14, 0.2]],
  relevos: [{ s: 0.08, f: -50, a: 0.035, ds: 0.07, df: 25 }, { s: 0.5, f: 14, a: 0.015, ds: 0.4, df: 9 }],
});
const boca = (s: number, f: number) => s > 0.05 && s < 1.18 && f < -24;
const furo = (s: number, f: number) => ((s - 0.12) / 0.042) ** 2 + ((f - 38) / 14) ** 2 < 1;
const orbita = (s: number, f: number) => ((s - OLHO.s) / 0.1) ** 2 + ((f - OLHO.f) / 17) ** 2 < 1;
const corEsc = (s: number, f: number, k: number) => {
  // pérola com sombra azulada, dorso turquesa que cresce para o pescoço, focinho creme
  const dorso = THREE.MathUtils.smoothstep(f, 40, 78) * (0.42 + 0.58 * THREE.MathUtils.smoothstep(s, 0.6, 2.0));
  const c = mis(k > 0.55 ? "#eef2f8" : "#c3d2e4", k > 0.5 ? "#1488a6" : "#35b4c8", dorso);
  if (s < 0.7) c.lerp(C("#fbeedd"), 0.45 * (1 - s / 0.7));
  return c.multiplyScalar(0.8 + k * 0.24);
};
let _d: ReturnType<typeof dados> | null = null;
function dados() {
  const r = rng(88);
  const tam = (s: number) => (s < 0.2 ? 0.052 : s < 1.2 ? 0.05 + 0.012 * s : 0.066 + (s - 1.2) * 0.031);
  const escamas = fileiras({
    sup: TRONCO, s0: 0.034, s1: 4.3, tam, seed: 3, levanta: 0.2,
    pula: (s, f) => boca(s, f) || furo(s, f) || orbita(s, f) || (s > 1.75 && f < -52),
    escala: (s, f) => {
      const crista = THREE.MathUtils.smoothstep(f, 66, 86) * (s < 1.1 ? 0.75 : 0.4);
      const arcada = s > 0.82 && s < 1.32 && f > 42 && f < 64 ? 0.5 : 0;
      return 1 + crista + arcada;
    },
    cor: corEsc,
  });
  const mand = fileiras({ sup: MAND, s0: 0.03, s1: 1.42, tam: () => 0.056, seed: 4, levanta: 0.18, pula: (_, f) => f > 24, cor: (s, f, k) => mis("#f4eee4", "#d5dfe8", k).multiplyScalar(0.84 + k * 0.2) });
  // placas largas da barriga do pescoço
  const placas: Peca[] = [];
  for (let s = 1.72; s < 4.3; s += 0.12 + (s - 1.7) * 0.012) {
    const q = TRONCO.quadro(s, -Math.PI / 2);
    const w = 0.52 + (s - 1.7) * 0.2;
    placas.push(peca(q.p.clone().addScaledVector(q.n, -0.05), q.cauda.clone().multiplyScalar(0.98).addScaledVector(q.n, 0.18), q.n, w, 0.27, 0.2, mis("#f6e6c4", "#dcbc80", r())));
  }
  const L: Peca[] = [];
  const lam = (s: number, f: number, lado: number, comp: number, larg: number, ergue: number, abre: number, c: THREE.Color) => {
    const a = lado > 0 ? f * G : Math.PI - f * G;
    const q = TRONCO.quadro(s, a);
    const d = q.cauda.clone().multiplyScalar(Math.cos(ergue)).addScaledVector(q.n, Math.sin(ergue)).add(vec(lado * abre, 0, 0));
    L.push(peca(q.p.clone().addScaledVector(q.n, -0.03), d, q.n.clone().add(vec(lado * 0.3, 0.2, 0.35)), larg, comp, larg * 1.5, c));
  };
  const cj = () => mis("#fff6e6", "#e6eef4", r()).multiplyScalar(0.9 + r() * 0.14);
  // juba: três fileiras em leque no alto do crânio
  [
    { s: 1.34, n: 9, c: 0.62, e: 1.12 },
    { s: 1.46, n: 11, c: 0.9, e: 0.98 },
    { s: 1.6, n: 11, c: 1.08, e: 0.82 },
    { s: 1.76, n: 10, c: 0.95, e: 0.64 },
  ].forEach((q, j) => {
    for (let i = 0; i < q.n; i++) {
      const u = (i / (q.n - 1)) * 2 - 1;
      lam(q.s + r() * 0.05, 90 - Math.abs(u) * 62, u >= 0 ? 1 : -1, q.c * (1 - 0.38 * u * u) * (0.9 + r() * 0.2), 0.115 + r() * 0.03, q.e + (r() - 0.5) * 0.12, u * 0.22 * (u >= 0 ? 1 : -1), j === 0 ? mis("#1f9cb6", "#a8e4e6", r()) : cj());
    }
  });
  // leque das bochechas
  for (const lado of [-1, 1]) for (let i = 0; i < 9; i++) lam(1.5 + (i % 3) * 0.06, 26 - i * 8, lado, 0.34 + r() * 0.22, 0.09, 0.42, 0.25, cj());
  // crista descendo o pescoço
  for (let s = 1.95; s < 4.2; s += 0.13) lam(s, 90, r() > 0.5 ? 1 : -1, 0.42 + 0.1 * Math.sin(s * 9), 0.14, 0.78, 0, mis("#128aa6", "#7fd6de", r()));
  // barbicha e espinhos do queixo
  const B: Peca[] = [];
  for (let i = 0; i < 22; i++) {
    const s = 0.1 + (i % 11) * 0.085,
      a = -Math.PI / 2 + (i < 11 ? 1 : -1) * (0.25 + r() * 0.5);
    const q = MAND.quadro(s, a);
    B.push(peca(q.p, q.cauda.clone().multiplyScalar(0.75).addScaledVector(q.n, 0.6), q.n, 0.045, 0.16 + r() * 0.16, 0.08, cj()));
  }
  // dentes
  const dentes: { mand: boolean; p: V3; l: number; w: number; rx: number; rz: number }[] = [];
  const poe = (mandibula: boolean, s: number, l: number, w: number) => {
    for (const lado of [-1, 1]) {
      const f = (mandibula ? 32 : -30) * G;
      const p = (mandibula ? MAND : TRONCO).ponto(s, lado > 0 ? f : Math.PI - f);
      p.x *= 0.93;
      dentes.push({ mand: mandibula, p: [p.x, p.y + (mandibula ? 1 : -1) * l * 0.4, p.z], l, w, rx: (mandibula ? 0 : Math.PI) + (mandibula ? -0.12 : 0.12), rz: lado * (mandibula ? -0.08 : 0.08) });
    }
  };
  [[0.05, 0.08], [0.1, 0.11], [0.17, 0.2], [0.26, 0.1], [0.34, 0.12], [0.42, 0.09], [0.51, 0.15], [0.6, 0.09], [0.69, 0.11], [0.78, 0.08], [0.87, 0.09]].forEach(([s, l]) => poe(false, s, l, 0.018 + l * 0.11));
  [[0.05, 0.1], [0.12, 0.19], [0.21, 0.09], [0.3, 0.12], [0.39, 0.09], [0.48, 0.13], [0.57, 0.08], [0.66, 0.1], [0.75, 0.08], [0.84, 0.08]].forEach(([s, l]) => poe(true, s, l, 0.018 + l * 0.11));
  // ponta do focinho e do queixo: escudos grandes que fecham a roseta
  const z = vec(0, 0.15, 1);
  const cn = (k: number) => mis("#e9edf2", "#c9d6e2", k);
  const nariz = [
    peca(vec(-0.052, -0.045, 1.782), vec(-0.35, 1, -0.05), z.clone().add(vec(-0.5, 0, 0)), 0.11, 0.13, 0.13, cn(0.6)),
    peca(vec(0.052, -0.045, 1.782), vec(0.35, 1, -0.05), z.clone().add(vec(0.5, 0, 0)), 0.11, 0.13, 0.13, cn(0.4)),
    peca(vec(0, -0.05, 1.795), vec(0, 1, -0.12), z, 0.125, 0.15, 0.15, cn(0.2)),
  ];
  const queixo = [
    peca(vec(-0.03, -0.075, 1.668), vec(-0.4, -1, -0.2), vec(-0.4, -0.1, 1), 0.09, 0.1, 0.1, cn(0.5)),
    peca(vec(0.03, -0.075, 1.668), vec(0.4, -1, -0.2), vec(0.4, -0.1, 1), 0.09, 0.1, 0.1, cn(0.3)),
  ];
  // pele por baixo: âmbar entre as escamas, carne na boca, escuro na narina e na órbita
  const pele = TRONCO.malha(0, 4.4, (s, f) => (furo(s, f) ? C("#1c0d0a") : orbita(s, f) ? C("#2a160c") : boca(s, f) ? mis("#a83a44", "#5a1420", s / 1.2) : C("#6e3f0e")), 420, 144);
  const peleM = MAND.malha(0, 1.5, (s, f) => (f > 20 ? mis("#b04450", "#5a1420", s / 1.3) : C("#6e3f0e")), 160, 90);
  return { nariz, queixo, escamas, mand, placas, laminas: L, barba: B, dentes, pele, peleM, gE: geoEscama(), gP: geoEscama("#b8741a", 0.2), gL: geoLamina() };
}
const tIris = () =>
  canvasTex("dg-iris", 512, 512, (ctx, w, h) => {
    const g = ctx.createRadialGradient(w / 2, h / 2, 10, w / 2, h / 2, w / 2);
    g.addColorStop(0, "#fff2a8");
    g.addColorStop(0.35, "#ffb02a");
    g.addColorStop(0.7, "#d8480c");
    g.addColorStop(0.93, "#5a1206");
    g.addColorStop(1, "#120302");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
    const r = rng(4);
    for (let i = 0; i < 260; i++) {
      const a = r() * 6.28,
        r0 = 40 + r() * 50,
        r1 = 130 + r() * 110;
      ctx.strokeStyle = r() > 0.5 ? `rgba(255,232,130,${0.4 * r()})` : `rgba(90,18,4,${0.45 * r()})`;
      ctx.lineWidth = 1 + r() * 4;
      ctx.beginPath();
      ctx.moveTo(w / 2 + Math.cos(a) * r0, h / 2 + Math.sin(a) * r0);
      ctx.lineTo(w / 2 + Math.cos(a + 0.05) * r1, h / 2 + Math.sin(a + 0.05) * r1);
      ctx.stroke();
    }
    ctx.fillStyle = "#050202";
    ctx.beginPath();
    ctx.moveTo(w / 2, h * 0.14);
    ctx.quadraticCurveTo(w * 0.62, h / 2, w / 2, h * 0.86);
    ctx.quadraticCurveTo(w * 0.38, h / 2, w / 2, h * 0.14);
    ctx.fill();
  });
const mk = () => {
  const P = (o: THREE.MeshPhysicalMaterialParameters) => new THREE.MeshPhysicalMaterial(o);
  return {
    escama: P({ vertexColors: true, roughness: 0.4, metalness: 0.06, clearcoat: 0.35, clearcoatRoughness: 0.35, side: THREE.DoubleSide }),
    lamina: P({ vertexColors: true, roughness: 0.5, side: THREE.DoubleSide, sheen: 0.4, sheenColor: C("#ffe6c0") }),
    pele: P({ vertexColors: true, roughness: 0.45, side: THREE.DoubleSide, clearcoat: 0.25 }),
    chifre: P({ color: "#a87a26", roughness: 0.38, metalness: 0.25, clearcoat: 0.4 }),
    marfim: P({ color: "#fff6e0", roughness: 0.22, clearcoat: 0.6 }),
    bigode: P({ color: "#fff3dc", roughness: 0.45 }),
    iris: new THREE.MeshStandardMaterial({ map: tIris(), emissiveMap: tIris(), emissive: C("#ffffff"), emissiveIntensity: 0.55, roughness: 0.3 }),
    globo: P({ color: "#1a0a06", roughness: 0.2 }),
    cornea: P({ color: "#ffffff", transparent: true, opacity: 0.16, roughness: 0.02, clearcoat: 1, specularIntensity: 1 }),
    palp: P({ color: "#7a5a34", roughness: 0.5, clearcoat: 0.3 }),
    lingua: P({ color: "#c2505c", roughness: 0.28, clearcoat: 0.6 }),
    luz: new THREE.MeshBasicMaterial({ color: "#ffffff" }),
  };
};
let _m: ReturnType<typeof mk> | null = null;
const anel = (r0: number, n: number) => (u: number) => r0 * Math.pow(1 - u, 0.85) * (1 + 0.075 * Math.abs(Math.sin(u * n * Math.PI)) * (1 - u)) + 0.004;

const Bigode: React.FC<{ lado: number; t: number; m: THREE.Material; de: V3; comp: number; fase: number; larg?: number; sobe?: number }> = ({ lado, t, m, de, comp, fase, larg = 0.026, sobe = 0 }) => {
  // corrente de segmentos que ondula
  const n = 26,
    L = comp / n;
  const itens: { p: THREE.Vector3; q: THREE.Quaternion; r: number }[] = [];
  const p = vec(...de);
  for (let i = 0; i < n; i++) {
    const u = i / n;
    const d = vec(lado * (1.05 - u * 0.55), 0.5 - u * 1.9 + sobe + Math.sin(t * 2 + fase - u * 5) * 0.32 * u, 0.42 - u * 0.95 + Math.cos(t * 1.7 + fase - u * 4) * 0.22 * u).normalize();
    itens.push({ p: p.clone().addScaledVector(d, L / 2), q: new THREE.Quaternion().setFromUnitVectors(vec(0, 1, 0), d), r: larg * Math.pow(1 - u, 0.7) + 0.003 });
    p.addScaledVector(d, L);
  }
  return (
    <>
      {itens.map((k, i) => (
        <mesh key={i} position={k.p} quaternion={k.q} scale={[k.r, L * 0.62, k.r]} material={m} castShadow>
          <capsuleGeometry args={[1, 1, 6, 12]} />
        </mesh>
      ))}
    </>
  );
};
// calota da íris com a textura projetada de frente (pupila em fenda vertical)
let _ir: THREE.BufferGeometry | null = null;
const geoIris = (R: number) => {
  if (_ir) return _ir;
  const g = new THREE.SphereGeometry(R, 48, 24, 0, Math.PI * 2, 0, 0.95);
  g.rotateX(Math.PI / 2);
  const p = g.getAttribute("position"),
    uv = g.getAttribute("uv"),
    m = R * Math.sin(0.95) * 2;
  for (let i = 0; i < p.count; i++) uv.setXY(i, 0.5 + p.getX(i) / m, 0.5 + p.getY(i) / m);
  return (_ir = g);
};
export const Dragao: React.FC<{ t: number; abre?: number; pisca?: number }> = ({ t, abre = 0.5, pisca = 0 }) => {
  const d = (_d ??= dados());
  const M = (_m ??= mk());
  const calota = geoIris;
  const PIV: V3 = [0, 0.1, 0.5];
  return (
    <group>
      <mesh geometry={d.pele} material={M.pele} castShadow receiveShadow />
      <Pecas g={d.gE} m={M.escama} lista={d.escamas} />
      <Pecas g={d.gP} m={M.escama} lista={d.placas} />
      <Pecas g={d.gE} m={M.escama} lista={d.nariz} />
      <Pecas g={d.gL} m={M.lamina} lista={d.laminas} />
      {d.dentes.filter((q) => !q.mand).map((q, i) => (
        <mesh key={i} position={q.p} rotation={[q.rx, 0, q.rz]} material={M.marfim} castShadow>
          <coneGeometry args={[q.w, q.l, 10]} />
        </mesh>
      ))}
      <group position={PIV} rotation={[abre * 0.62, 0, 0]}>
        <group position={[-PIV[0], -PIV[1], -PIV[2]]}>
          <mesh geometry={d.peleM} material={M.pele} castShadow receiveShadow />
          <Pecas g={d.gE} m={M.escama} lista={d.mand} />
          <Pecas g={d.gL} m={M.lamina} lista={d.barba} />
          <Pecas g={d.gE} m={M.escama} lista={d.queixo} />
          {d.dentes.filter((q) => q.mand).map((q, i) => (
            <mesh key={i} position={q.p} rotation={[q.rx, 0, q.rz]} material={M.marfim} castShadow>
              <coneGeometry args={[q.w, q.l, 10]} />
            </mesh>
          ))}
          <mesh geometry={tubo([[0, -0.06, 0.55], [0, -0.075, 0.95], [0, -0.055, 1.3], [0, -0.0, 1.5]], (u) => 0.095 * Math.pow(1 - u, 0.45) + 0.012, "dg-lingua", 30, 12)} scale={[1, 1, 1]} material={M.lingua} castShadow receiveShadow />
        </group>
      </group>
      {[-1, 1].map((l) => {
        const a = l > 0 ? OLHO.f * G : Math.PI - OLHO.f * G;
        const q = TRONCO.quadro(OLHO.s, a);
        const olhar = q.n.clone().multiplyScalar(0.75).add(vec(0, 0.05, 0.55)).normalize();
        const qt = new THREE.Quaternion().setFromUnitVectors(vec(0, 0, 1), olhar);
        const c = q.p.clone().addScaledVector(q.n, 0.012);
        const R = 0.104;
        return (
          <group key={l}>
            <group position={c} quaternion={qt}>
              <mesh material={M.globo}><sphereGeometry args={[R, 32, 24]} /></mesh>
              <mesh material={M.iris} geometry={calota(R * 1.012)} />
              <mesh material={M.cornea}><sphereGeometry args={[R * 1.05, 32, 24]} /></mesh>
              <mesh material={M.luz} position={[-R * 0.32, R * 0.42, R * 0.92]} scale={[1, 0.75, 0.3]}><sphereGeometry args={[R * 0.13, 12, 10]} /></mesh>
              <mesh material={M.luz} position={[R * 0.3, -R * 0.3, R * 0.98]} scale={[1, 1, 0.3]}><sphereGeometry args={[R * 0.055, 10, 8]} /></mesh>
              {/* pálpebras: a de cima inclinada (olhar bravo) */}
              <group rotation={[-1.0 + pisca * 1.15, 0, l * 0.3]}><mesh material={M.palp} castShadow><sphereGeometry args={[R * 1.13, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2]} /></mesh></group>
              <group rotation={[1.05 - pisca * 0.6, 0, 0]}><mesh material={M.palp} rotation={[Math.PI, 0, 0]}><sphereGeometry args={[R * 1.12, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2]} /></mesh></group>
            </group>
            <mesh geometry={tubo([[l * 0.2, 0.52, 0.3], [l * 0.3, 0.86, 0.12], [l * 0.42, 1.25, 0.1], [l * 0.46, 1.62, 0.34]], anel(0.092, 15), `dg-ch1${l}`, 150, 16)} material={M.chifre} castShadow receiveShadow />
            <mesh geometry={tubo([[l * 0.33, 0.36, 0.12], [l * 0.56, 0.5, -0.12], [l * 0.78, 0.55, -0.42], [l * 0.88, 0.76, -0.68]], anel(0.066, 12), `dg-ch2${l}`, 120, 14)} material={M.chifre} castShadow receiveShadow />
            {[0, 1, 2].map((k) => (
              <mesh key={k} geometry={tubo([[l * (0.05 + k * 0.01), 0.17 + k * 0.035, 1.56 - k * 0.17], [l * 0.065, 0.26 + k * 0.04, 1.5 - k * 0.17], [l * 0.06, 0.35 + k * 0.05, 1.38 - k * 0.17]], anel(0.024, 5), `dg-esp${l}${k}`, 40, 10)} material={M.chifre} castShadow />
            ))}
            <Bigode lado={l} t={t} m={M.bigode} de={[l * 0.18, 0.03, 1.55]} comp={2.1} fase={l} larg={0.021} />
            <Bigode lado={l} t={t} m={M.bigode} de={[l * 0.19, 0.0, 1.36]} comp={1.3} fase={l * 2 + 1} larg={0.013} sobe={-0.35} />
          </group>
        );
      })}
    </group>
  );
};
