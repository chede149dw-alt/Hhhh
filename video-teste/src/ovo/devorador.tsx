// Devorador de Inverno: caveira de gelo com tentáculos, caixa torácica oca com fogo azul,
// carne escura rachada, escamas de gelo nos ombros e garras. ~11 unidades de altura; frente +z.
import * as THREE from "three";
import React, { useMemo } from "react";
import { canvasTex } from "../bussola/lib/tex";
import { rng, V3 } from "../bussola/lib/util";
import { Revestimento, Parte } from "./pelagem";
import { esculpe, tubo, Tentaculo, Empurrao } from "./formas";

const PI = Math.PI;
const tCarne = () =>
  canvasTex("dv-carne", 512, 512, (ctx, w, h) => {
    ctx.fillStyle = "#10141f";
    ctx.fillRect(0, 0, w, h);
    const r = rng(20);
    for (let i = 0; i < 260; i++) {
      // fibras de músculo
      ctx.strokeStyle = r() > 0.5 ? `rgba(120,150,200,${0.12 * r()})` : `rgba(0,0,0,${0.5 * r()})`;
      ctx.lineWidth = 1 + r() * 5;
      const x = r() * w;
      ctx.beginPath();
      ctx.moveTo(x, 0);
      ctx.bezierCurveTo(x + (r() - 0.5) * 70, h * 0.3, x + (r() - 0.5) * 70, h * 0.7, x + (r() - 0.5) * 40, h);
      ctx.stroke();
    }
  });
// poucas rachaduras, grossas na raiz e finas na ponta, com halo (como a lava da referência)
const tRachas = () =>
  canvasTex("dv-rachas", 1024, 1024, (ctx, w, h) => {
    ctx.fillStyle = "#000";
    ctx.fillRect(0, 0, w, h);
    const r = rng(33);
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
    const galho = (x: number, y: number, a: number, lw: number, n: number) => {
      const pts: [number, number][] = [[x, y]];
      const filhos: [number, number, number, number, number][] = [];
      for (let k = 0; k < n; k++) {
        a += (r() - 0.5) * 1.1;
        const l = 14 + r() * 26;
        x += Math.cos(a) * l;
        y += Math.sin(a) * l;
        pts.push([x, y]);
        if (r() < 0.28 && lw > 1.6) filhos.push([x, y, a + (r() > 0.5 ? 0.9 : -0.9), lw * 0.55, Math.round(n * 0.55)]);
      }
      for (const [extra, cor] of [
        [16, "rgba(20,90,190,0.16)"],
        [7, "rgba(40,150,255,0.35)"],
        [0, "#d8f6ff"],
      ] as [number, string][]) {
        for (let k = 1; k < pts.length; k++) {
          ctx.strokeStyle = cor;
          ctx.lineWidth = Math.max(0.8, lw * (1 - k / pts.length)) + extra * (1 - (0.6 * k) / pts.length);
          ctx.beginPath();
          ctx.moveTo(...pts[k - 1]);
          ctx.lineTo(...pts[k]);
          ctx.stroke();
        }
      }
      filhos.forEach((f) => galho(...f));
    };
    for (let i = 0; i < 9; i++) galho(r() * w, r() * h, r() * 6.28, 7 + r() * 4, 13);
  });
const tOsso = () =>
  canvasTex("dv-osso", 512, 512, (ctx, w, h) => {
    ctx.fillStyle = "#dfe9f5";
    ctx.fillRect(0, 0, w, h);
    const r = rng(8);
    for (let i = 0; i < 700; i++) {
      ctx.fillStyle = r() > 0.6 ? `rgba(255,255,255,${0.25 * r()})` : `rgba(70,105,150,${0.16 * r()})`;
      ctx.beginPath();
      ctx.ellipse(r() * w, r() * h, 2 + r() * 14, 2 + r() * 6, r() * 3, 0, 7);
      ctx.fill();
    }
    ctx.lineCap = "round";
    for (let i = 0; i < 16; i++) {
      let x = r() * w,
        y = r() * h,
        a = r() * 6.28;
      ctx.strokeStyle = "rgba(25,45,80,0.55)";
      ctx.beginPath();
      ctx.lineWidth = 1 + r() * 2;
      ctx.moveTo(x, y);
      for (let k = 0; k < 9; k++) {
        a += (r() - 0.5) * 1.2;
        x += Math.cos(a) * 16;
        y += Math.sin(a) * 16;
        ctx.lineTo(x, y);
      }
      ctx.stroke();
    }
  });
type Mats = Record<"carne" | "osso" | "caveira" | "gelo" | "dente" | "preto" | "fogo" | "nucleo" | "gengiva" | "tent" | "tentP" | "dentro", THREE.MeshStandardMaterial>;
let _m: Mats | null = null;
const mats = (): Mats => {
  if (_m) return _m;
  const S = (o: THREE.MeshStandardMaterialParameters) => new THREE.MeshStandardMaterial(o);
  _m = {
    carne: S({ map: tCarne(), bumpMap: tCarne(), bumpScale: 4, emissiveMap: tRachas(), emissive: new THREE.Color("#4fc4ff"), emissiveIntensity: 2, roughness: 0.5 }),
    osso: S({ map: tOsso(), color: "#c3d1e0", bumpMap: tOsso(), bumpScale: 3, roughness: 0.5, emissive: new THREE.Color("#16345e"), emissiveIntensity: 0.12 }),
    caveira: S({ map: tOsso(), color: "#d3dfec", bumpMap: tOsso(), bumpScale: 4, vertexColors: true, roughness: 0.5, emissiveMap: tRachas(), emissive: new THREE.Color("#3fb4ff"), emissiveIntensity: 1.1 }),
    gelo: S({ color: "#a9e4ff", roughness: 0.08, emissive: new THREE.Color("#1f7fd0"), emissiveIntensity: 0.55, transparent: true, opacity: 0.92, flatShading: true }),
    dente: S({ color: "#f6fbff", roughness: 0.22, emissive: new THREE.Color("#9fb8d8"), emissiveIntensity: 0.22 }),
    preto: S({ color: "#020409", roughness: 1 }),
    fogo: S({ color: "#2a9cff", emissive: new THREE.Color("#2a9cff"), emissiveIntensity: 2.2, transparent: true, opacity: 0.75, depthWrite: false }),
    nucleo: S({ color: "#dff8ff", emissive: new THREE.Color("#b8f0ff"), emissiveIntensity: 3.4 }),
    gengiva: S({ color: "#0b0f1a", roughness: 0.6 }),
    tent: S({ color: "#131a2a", roughness: 0.38, emissive: new THREE.Color("#0a2c58"), emissiveIntensity: 0.45 }),
    tentP: S({ color: "#7fdcff", roughness: 0.2, emissive: new THREE.Color("#2fb4ff"), emissiveIntensity: 1.5 }),
    dentro: S({ color: "#01040a", roughness: 1, emissive: new THREE.Color("#0c3f86"), emissiveIntensity: 0.2 }),
  };
  return _m;
};
const E: React.FC<{ p?: V3; s: V3 | number; m: THREE.Material; r?: V3; seg?: number }> = ({ p = [0, 0, 0], s, m, r, seg = 24 }) => (
  <mesh position={p} rotation={r} scale={typeof s === "number" ? [s, s, s] : s} material={m} castShadow receiveShadow>
    <sphereGeometry args={[1, seg, Math.round(seg * 0.7)]} />
  </mesh>
);
const Labareda: React.FC<{ p: V3; s: number; t: number; n?: number; r?: V3 }> = ({ p, s, t, n = 5, r }) => {
  const M = mats();
  return (
    <group position={p} scale={s} rotation={r}>
      {Array.from({ length: n }, (_, k) => {
        const a = (k / n) * PI * 2;
        const h = 0.75 + 0.35 * Math.sin(t * 11 + k * 2.3);
        return (
          <mesh key={k} position={[Math.cos(a) * 0.12, h * 0.42, Math.sin(a) * 0.12]} rotation={[Math.sin(a + t * 5) * 0.18, 0, Math.cos(a + t * 6) * 0.18]} scale={[1, h, 1]} material={M.fogo}>
            <coneGeometry args={[0.17, 1, 8]} />
          </mesh>
        );
      })}
    </group>
  );
};

// ---------- caveira ----------
const par = (d: V3, a: number, s: number, cor?: number): Empurrao[] => [
  { d, a, s, cor },
  { d: [-d[0], d[1], d[2]], a, s, cor },
];
const CRANIO: Empurrao[] = [
  ...par([0.42, 0.06, 0.9], -0.5, 0.2, 0.97), // órbitas
  ...par([0.62, 0.16, 0.75], -0.2, 0.12, 0.8), // canto de fora puxado para cima
  ...par([0.24, 0.02, 0.95], -0.16, 0.12, 0.7),
  ...par([0.17, 0.2, 0.95], 0.2, 0.09), // sobrancelha: baixa no meio…
  ...par([0.4, 0.36, 0.85], 0.26, 0.1),
  ...par([0.64, 0.46, 0.65], 0.2, 0.13), // …e alta por fora (brava)
  ...par([0.74, -0.2, 0.64], 0.3, 0.13), // maçãs do rosto
  ...par([0.66, -0.52, 0.5], -0.24, 0.16, 0.6), // bochecha funda
  { d: [0, 0.62, 0.78], a: -0.05, s: 0.12, cor: 0.35 },
  ...par([0.95, 0.1, 0.25], -0.15, 0.24, 0.3), // têmporas
  ...par([0.09, -0.2, 0.97], -0.22, 0.075, 0.95), // nariz
  { d: [0, -0.04, 1], a: 0.1, s: 0.09 }, // osso do nariz
  { d: [0, -0.52, 0.86], a: 0.1, s: 0.3 }, // maxila
  { d: [0, 0.8, -0.35], a: 0.18, s: 0.5 }, // topo alongado para trás
  { d: [0, -0.9, -0.1], a: -0.45, s: 0.5, cor: 0.6 },
];
const arco = (f: number, y0: number, sobe: number, a = 0.98, z0 = 0.18, zr = 0.98): V3 => [a * Math.sin(f), y0 + sobe * Math.pow(Math.abs(f) / 1.35, 2.2), z0 + zr * Math.cos(f)];
const ARCO_C = Array.from({ length: 13 }, (_, i) => arco(-1.35 + (i / 12) * 2.7, -0.5, 0.36));
const ARCO_B = Array.from({ length: 13 }, (_, i) => arco(-1.45 + (i / 12) * 2.9, -0.92, 0.62, 0.95, 0.12, 0.98));
const DENTES = (() => {
  const r = rng(51);
  const f = (n: number, base: number) => Array.from({ length: n }, (_, i) => ({ f: -1.22 + (i / (n - 1)) * 2.44, l: base * (0.7 + r() * 0.6) * (i % 5 === 2 ? 1.35 : 1), g: (r() - 0.5) * 0.22 }));
  return { c: f(19, 0.52), b: f(18, 0.44) };
})();
const TENT = (() => {
  const r = rng(64);
  return Array.from({ length: 24 }, (_, i) => {
    const a = (i / 24) * PI * 2 + r() * 0.2; // espalhados no topo e na nuca
    const R = 0.35 + (i % 3) * 0.22;
    return { p: [Math.sin(a) * R * 0.95, 0.98 - R * 0.35, -0.3 + Math.cos(a) * R * 0.75 - 0.15] as V3, rx: -0.55 + Math.cos(a) * 0.55, rz: -Math.sin(a) * 1.05, comp: 1.9 + r() * 1.7, larg: 0.1 + r() * 0.06, fase: r() * 6, curva: Math.cos(a) > 0.2 ? -0.16 : 0.12 };
  });
})();
const Caveira: React.FC<{ t: number; boca: number; fogo: number }> = ({ t, boca, fogo }) => {
  const M = mats();
  const cr = useMemo(() => esculpe("dv-cranio", [0.98, 1.02, 1.08], CRANIO, 128), []);
  const gC = tubo(ARCO_C.map((q) => [q[0] * 1.0, q[1] + 0.07, q[2] - 0.02] as V3), (u) => 0.105 + 0.035 * Math.sin(u * PI) + 0.014 * Math.sin(u * PI * 38), "dv-gengC", 120, 12);
  const gB = tubo(ARCO_B.map((q) => [q[0], q[1] - 0.05, q[2]] as V3), (u) => 0.075 + 0.085 * Math.pow(Math.sin(u * PI), 3), "dv-mand", 60, 10);
  const gBg = tubo(ARCO_B.map((q) => [q[0] * 0.97, q[1] + 0.13, q[2] * 0.98] as V3), () => 0.055, "dv-gengB", 50, 8);
  const ab = 0.06 + boca * 0.55;
  return (
    <group>
      <mesh geometry={cr} material={M.caveira} castShadow receiveShadow />
      {/* olhos: pupila de fogo dentro da órbita */}
      {[-1, 1].map((s) => (
        <group key={s}>
          <group position={[s * 0.41, 0.06, 0.6]}>
            <E s={[0.24, 0.2, 0.16]} r={[0, 0, s * 0.35]} m={M.preto} seg={18} />
            {/* fenda de fogo inclinada: baixa no meio, alta por fora */}
            <E p={[0, -0.015, 0.16]} r={[0, s * 0.35, s * 0.42]} s={[0.15 * (0.4 + 0.6 * fogo), 0.042, 0.05]} m={M.nucleo} seg={16} />
            <Labareda p={[s * 0.1, 0.05, 0.14]} s={0.5 * fogo} t={t + s * 3} n={4} r={[-0.5, 0, -s * 0.75]} />
          </group>
          {/* arcada da sobrancelha por cima do olho */}
          <mesh geometry={tubo([[s * 0.06, 0.06, 1.12], [s * 0.3, 0.2, 1.06], [s * 0.6, 0.42, 0.84], [s * 0.86, 0.66, 0.42]], (u) => (0.1 * Math.pow(1 - u, 0.6) + 0.02) * Math.min(1, 0.12 + Math.sqrt(u) * 2.2), `dv-arcada${s}`, 26, 9)} material={M.osso} castShadow receiveShadow />
        </group>
      ))}
      <pointLight position={[0, -0.75, 1.75]} color="#59c4ff" intensity={2.2 * fogo} distance={6} decay={2} />
      {/* maxila: gengiva e dentes irregulares */}
      <mesh geometry={gC} material={M.osso} castShadow receiveShadow />
      {DENTES.c.map((d, i) => {
        const p = arco(d.f, -0.5, 0.36);
        return (
          <mesh key={i} position={[p[0] * 1.03, p[1] - d.l * 0.42, p[2] + 0.02]} rotation={[PI, -d.f, d.g]} material={M.dente} castShadow>
            <coneGeometry args={[0.08, d.l, 9]} />
          </mesh>
        );
      })}
      {/* garganta que brilha */}
      <E p={[0, -0.62 - ab * 0.35, 0.28]} s={[0.72, 0.22 + ab * 0.55, 0.62]} m={M.dentro} />
      {/* mandíbula (abre) */}
      <group position={[0, -0.25, 0.05]} rotation={[ab, 0, 0]}>
        <group position={[0, 0.25, -0.05]}>
          <mesh geometry={gB} material={M.osso} castShadow receiveShadow />
          <mesh geometry={gBg} material={M.gengiva} />
          {DENTES.b.map((d, i) => {
            const p = arco(d.f, -0.92, 0.62, 0.93, 0.12, 0.98);
            return (
              <mesh key={i} position={[p[0], p[1] + 0.12 + d.l * 0.45, p[2]]} rotation={[0, d.f, d.g]} material={M.dente} castShadow>
                <coneGeometry args={[0.075, d.l, 9]} />
              </mesh>
            );
          })}
          {/* queixo de gelo */}
          {[-0.3, 0, 0.3].map((x, i) => (
            <mesh key={i} position={[x, -1.22 + Math.abs(x) * 0.25, 0.98 - Math.abs(x) * 0.2]} rotation={[PI - 0.25, 0, -x * 0.6]} material={M.gelo} castShadow>
              <coneGeometry args={[0.1, 0.62 - Math.abs(x) * 0.5, 6]} />
            </mesh>
          ))}
        </group>
      </group>
      {/* chifres curvos */}
      {[-1, 1].map((s) => (
        <mesh key={`h${s}`} geometry={tubo([[s * 0.66, 0.55, 0.05], [s * 1.25, 0.95, 0], [s * 1.75, 1.6, 0.2], [s * 1.7, 2.35, 0.55]], (u) => 0.24 * (1 - u) + 0.012, `dv-chifre${s}`, 36, 9)} material={M.gelo} castShadow />
      ))}
      {TENT.map((k, i) => (
        <group key={i} position={k.p} rotation={[k.rx, 0, k.rz]}>
          <Tentaculo comp={k.comp} larg={k.larg} t={t} fase={k.fase} curva={k.curva} m={M.tent} ponta={M.tentP} />
        </group>
      ))}
    </group>
  );
};

// ---------- corpo ----------
const COSTELAS = [0, 1, 2, 3, 4, 5].map((k) => ({ y: 7.55 - k * 0.52, w: [1.25, 1.5, 1.55, 1.42, 1.2, 0.95][k], r: 0.125 - k * 0.008 }));
const PL_OMBRO: Parte[] = [{ c: [0, 0.08, 0], r: [0.78, 0.7, 0.74], fluxo: [0, -1, 0], filtro: (u) => u.y > -0.35 }];
const PL_BRACO: Parte[] = [{ c: [0, -1.35, -0.03], r: [0.38, 1.1, 0.42], fluxo: [0, -1, 0], filtro: (u) => u.z < 0.45 }];
const PL_ANTE: Parte[] = [{ c: [0, -1.3, -0.02], r: [0.34, 1.15, 0.38], fluxo: [0, -1, 0], filtro: (u) => u.z < 0.35 }];
const PL_COSTAS: Parte[] = [{ c: [0, 7.2, -0.75], r: [1.5, 1.25, 0.75], fluxo: [0, -1, 0], filtro: (u) => u.z < 0.25 }];
const corPl = (p: THREE.Vector3, n: THREE.Vector3, k: number) => new THREE.Color(k > 0.82 ? "#8fd4f2" : k > 0.4 ? "#3d6d96" : "#27486c").multiplyScalar(0.8 + k * 0.4);
const DEDOS = [-0.32, -0.12, 0.1, 0.3];
const Mao: React.FC<{ s: number; fecha?: number }> = ({ s, fecha = 0.35 }) => {
  const M = mats();
  const dedo = (x: number, y: number, rz: number, l: number, k: number) => (
    <group key={k} position={[x, y, 0.08]} rotation={[-0.15, 0, rz]}>
      <mesh position={[0, -l * 0.5, 0]} material={M.osso} castShadow>
        <capsuleGeometry args={[0.075, l * 0.8, 4, 8]} />
      </mesh>
      <group position={[0, -l, 0]} rotation={[-fecha, 0, 0]}>
        <E s={0.1} m={M.osso} seg={10} />
        <mesh position={[0, -l * 0.42, 0]} material={M.osso} castShadow>
          <capsuleGeometry args={[0.062, l * 0.62, 4, 8]} />
        </mesh>
        <group position={[0, -l * 0.8, 0]} rotation={[-fecha * 0.8, 0, 0]}>
          <mesh geometry={tubo([[0, 0.05, 0], [0, -0.3, 0.03], [0, -0.62, 0.14], [0, -0.85, 0.32]], (u) => 0.085 * (1 - u) + 0.004, "dv-garra", 18, 7)} material={M.gelo} castShadow />
        </group>
      </group>
    </group>
  );
  return (
    <group>
      <E p={[0, -0.22, 0]} s={[0.42, 0.36, 0.2]} m={M.carne} />
      {DEDOS.map((x, k) => dedo(x, -0.42 + Math.abs(x) * 0.2, x * 0.55, 0.52 - Math.abs(x) * 0.25, k))}
      {dedo(-s * 0.4, -0.1, -s * 0.95, 0.4, 9)}
    </group>
  );
};
export const Devorador: React.FC<{ t: number; boca?: number; bracoE?: number; bracoD?: number; inclina?: number; fogo?: number }> = ({ t, boca = 0, bracoE = 0, bracoD = 0, inclina = 0, fogo = 1 }) => {
  const M = mats();
  const pulso = 0.82 + 0.18 * Math.sin(t * 3.2);
  M.carne.emissiveIntensity = 1.9 * fogo * pulso;
  M.dentro.emissiveIntensity = 0.12 + boca * 0.25;
  const resp = Math.sin(t * 1.7) * 0.03;
  const braco = (s: number, ang: number) => (
    <group position={[s * 1.95, 7.75, -0.1]} rotation={[ang, 0, s * 0.24]}>
      <E s={[0.72, 0.64, 0.68]} m={M.carne} />
      <Revestimento tipo="escama" partes={PL_OMBRO} cor={corPl} tam={0.27} comp={0.42} inclina={0.3} densidade={46} seed={30 + s} rough={0.22} metal={0.2} emissivo="#1c5c96" emissivoI={0.25} />
      {[0, 1, 2, 3, 4].map((k) => (
        <mesh key={k} position={[s * (0.05 + k * 0.13), 0.5 - k * 0.07, -0.28 + (k % 3) * 0.24]} rotation={[-0.35 + (k % 3) * 0.3, 0, -s * (0.05 + k * 0.24)]} material={M.gelo} castShadow>
          <coneGeometry args={[0.17 - k * 0.012, 1.75 - k * 0.24, 6]} />
        </mesh>
      ))}
      {/* braço comprido e magro */}
      <E p={[0, -0.95, 0]} s={[0.36, 0.95, 0.38]} m={M.carne} />
      <E p={[0, -1.8, 0]} s={[0.25, 0.75, 0.26]} m={M.carne} />
      <Revestimento tipo="escama" partes={PL_BRACO} cor={corPl} tam={0.2} comp={0.34} inclina={0.22} densidade={60} seed={34 + s} rough={0.22} metal={0.2} emissivo="#1c5c96" emissivoI={0.25} />
      <group position={[0, -2.55, 0]} rotation={[-0.55, 0, -s * 0.08]}>
        <E s={0.32} m={M.osso} seg={16} />
        <mesh position={[0, 0.1, -0.42]} rotation={[-PI / 2 - 0.4, 0, 0]} material={M.gelo} castShadow>
          <coneGeometry args={[0.14, 0.95, 6]} />
        </mesh>
        <E p={[0, -0.85, 0]} s={[0.33, 0.95, 0.35]} m={M.carne} />
        <E p={[0, -1.85, 0]} s={[0.2, 0.8, 0.2]} m={M.carne} />
        <Revestimento tipo="escama" partes={PL_ANTE} cor={corPl} tam={0.18} comp={0.32} inclina={0.22} densidade={66} seed={37 + s} rough={0.22} metal={0.2} emissivo="#1c5c96" emissivoI={0.25} />
        <group position={[0, -2.55, 0.02]} rotation={[-0.15, s * 0.5, 0]} scale={1.18}>
          <Mao s={s} />
        </group>
      </group>
    </group>
  );
  return (
    <group rotation={[inclina, 0, 0]}>
      {/* costas largas com escamas; o peito fica oco */}
      <E p={[0, 7.2, -0.72]} s={[1.5, 1.25 + resp, 0.72]} m={M.carne} seg={32} />
      <Revestimento tipo="escama" partes={PL_COSTAS} cor={corPl} tam={0.3} comp={0.46} inclina={0.25} densidade={40} seed={40} rough={0.22} metal={0.2} emissivo="#1c5c96" emissivoI={0.25} />
      <E p={[0, 5.6, -0.62]} s={[0.72, 1.35, 0.42]} m={M.carne} />
      <E p={[0, 4.15, -0.2]} s={[0.98, 0.72, 0.66]} m={M.carne} />
      {/* coluna */}
      {Array.from({ length: 11 }, (_, k) => (
        <group key={k} position={[0, 4.3 + k * 0.38, -0.32 - Math.sin((k / 10) * PI) * 0.12]}>
          <E s={[0.21, 0.15, 0.2]} m={M.osso} seg={12} />
          <mesh position={[0, 0, -0.95 + Math.abs(k - 7) * 0.04]} rotation={[-PI / 2 - 0.35, 0, 0]} material={M.gelo} castShadow>
            <coneGeometry args={[0.15, 0.6 + (k > 3 ? 0.85 : 0.2), 6]} />
          </mesh>
        </group>
      ))}
      {/* costelas: da coluna, em volta do vão, até o esterno */}
      {COSTELAS.map((c, k) =>
        [-1, 1].map((s) => (
          <mesh
            key={`${k}${s}`}
            geometry={tubo([[s * 0.15, c.y + 0.2, -0.45], [s * c.w * 0.75, c.y + 0.26, -0.35], [s * c.w, c.y, 0.22], [s * c.w * 0.72, c.y - 0.26, 0.86], [s * 0.18, c.y - 0.24 + k * 0.03, 1.12 - k * 0.05]], (u) => c.r * (0.8 + 0.45 * Math.sin(u * PI)), `dv-cost${k}${s}`, 34, 9)}
            scale={[1 + resp, 1, 1 + resp]}
            material={M.osso}
            castShadow
            receiveShadow
          />
        ))
      )}
      <mesh geometry={tubo([[0, 7.65, 1.0], [0, 7.0, 1.16], [0, 6.1, 1.12], [0, 5.15, 0.88]], (u) => 0.17 - 0.09 * u, "dv-esterno", 24, 9)} material={M.osso} castShadow />
      {[-1, 1].map((s) => (
        <mesh key={s} geometry={tubo([[s * 0.1, 7.75, 0.98], [s * 0.8, 8.05, 0.75], [s * 1.75, 8.0, 0.12]], (u) => 0.13 + 0.05 * Math.sin(u * PI), `dv-clav${s}`, 20, 8)} material={M.osso} castShadow />
      ))}
      {/* coração de fogo azul dentro do vão */}
      <E p={[0, 6.35, 0.18]} s={0.34 * (0.85 + 0.15 * pulso) * fogo} m={M.nucleo} />
      <Labareda p={[0, 6.2, 0.18]} s={1.5 * fogo} t={t} n={7} />
      <pointLight position={[0, 6.4, 0.55]} color="#4fb8ff" intensity={38 * fogo * pulso} distance={9} decay={2} />
      <pointLight position={[0, 6.2, 2.2]} color="#4fb8ff" intensity={12 * fogo} distance={14} decay={2} />
      {/* luz fria de cima que recorta a caveira e as costelas */}
      <pointLight position={[-3.6, 12.4, 6.2]} color="#dcecff" intensity={420 * fogo} distance={46} decay={2} />
      {/* bacia */}
      {[-1, 1].map((s) => (
        <mesh key={`b${s}`} geometry={tubo([[0, 3.75, 0.55], [s * 0.6, 3.85, 0.62], [s * 1.05, 4.45, 0.2], [s * 0.7, 4.85, -0.3]], (u) => 0.13 + 0.09 * Math.sin(u * PI), `dv-bacia${s}`, 24, 8)} material={M.osso} castShadow />
      ))}
      {braco(-1, bracoE)}
      {braco(1, bracoD)}
      {/* pescoço curvado para a frente */}
      <mesh geometry={tubo([[0, 7.75, -0.5], [0, 8.35, -0.1], [0, 8.75, 0.3]], (u) => 0.52 - 0.12 * u, "dv-pescoco", 20, 14)} material={M.carne} castShadow />
      <group position={[0, 9.25, 0.75]} rotation={[0.1 + Math.sin(t * 0.7) * 0.03 - boca * 0.22, Math.sin(t * 0.45) * 0.08, Math.sin(t * 0.6) * 0.04]} scale={1.22}>
        <Caveira t={t} boca={boca} fogo={fogo} />
      </group>
      {[-1, 1].map((s) => (
        <group key={s} position={[s * 0.66, 3.7, -0.1]}>
          <E p={[0, -1.0, 0]} s={[0.46, 1.25, 0.48]} m={M.carne} />
          <E p={[0, -2.25, 0.12]} s={0.36} m={M.osso} seg={16} />
          <E p={[0, -3.4, 0]} s={[0.34, 1.25, 0.36]} m={M.carne} />
        </group>
      ))}
    </group>
  );
};
