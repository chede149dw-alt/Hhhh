// Feras do filme 4 no padrão da referência 4: pelo/escamas/penas instanciados, olhos com brilho,
// dentes, garras, rachaduras brilhando. Mesmas props das versões antigas.
import * as THREE from "three";
import React, { useMemo } from "react";
import { canvasTex } from "../bussola/lib/tex";
import { rng, V3 } from "../bussola/lib/util";
import { Revestimento, Parte } from "./pelagem";

const mc = new Map<string, THREE.MeshStandardMaterial>();
const Mt = (c: string, r = 0.7, e?: string, ei = 1, metal = 0) => {
  const k = `${c}|${r}|${e}|${ei}|${metal}`;
  if (!mc.has(k)) mc.set(k, new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: metal, emissive: new THREE.Color(e ?? "#000"), emissiveIntensity: e ? ei : 0 }));
  return mc.get(k)!;
};
const Esf: React.FC<{ p?: V3; s: V3 | number; m: THREE.Material; r?: V3; seg?: number; sombra?: boolean }> = ({ p = [0, 0, 0], s, m, r, seg = 18, sombra = true }) => (
  <mesh position={p} scale={typeof s === "number" ? [s, s, s] : s} rotation={r} material={m} castShadow={sombra} receiveShadow>
    <sphereGeometry args={[1, seg, Math.round(seg * 0.7)]} />
  </mesh>
);
// olho brilhante com íris colorida, pupila e dois brilhos (como na referência)
const Olho: React.FC<{ p: V3; r: number; iris?: string; brilho?: number; sono?: number; rotY?: number; bravo?: number }> = ({ p, r, iris = "#3a2a1e", brilho = 0, sono = 0, rotY = 0, bravo = 0 }) => (
  <group position={p} rotation={[0, rotY, 0]}>
    <Esf s={r} m={Mt("#f8fbff", 0.15)} seg={14} />
    <Esf p={[0, 0, r * 0.55]} s={[r * 0.72, r * 0.72, r * 0.5]} m={Mt(iris, 0.2, brilho > 0 ? iris : undefined, brilho)} seg={14} sombra={false} />
    <Esf p={[0, 0, r * 0.82]} s={[r * 0.32, r * 0.42, r * 0.25]} m={Mt("#050508", 0.1)} seg={10} sombra={false} />
    <Esf p={[-r * 0.3, r * 0.32, r * 0.95]} s={r * 0.18} m={Mt("#ffffff", 0.1, "#ffffff", 1.5)} seg={8} sombra={false} />
    <Esf p={[r * 0.25, -r * 0.2, r * 0.97]} s={r * 0.08} m={Mt("#ffffff", 0.1, "#ffffff", 1.5)} seg={6} sombra={false} />
    {/* pálpebra (sono) e sobrancelha brava */}
    {sono > 0 && <Esf p={[0, r * (1 - sono) * 0.9, 0]} s={[r * 1.12, r * 1.12, r * 1.12]} r={[-Math.PI / 2 + 0.2, 0, 0]} m={Mt("#e8f2ff", 0.8)} seg={12} />}
    {bravo > 0 && (
      <mesh position={[0, r * 1.05, r * 0.45]} rotation={[0, 0, -0.35 * bravo]} material={Mt("#1a1a24", 0.8)}>
        <boxGeometry args={[r * 2.4, r * 0.35, r * 0.4]} />
      </mesh>
    )}
  </group>
);
const v = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const jit = (c: THREE.Color, k: number, a = 0.12) => c.multiplyScalar(1 - a / 2 + k * a);

// ===================== URSINHO DE GELO (sentado, ~0,75 m; frente +z) =====================
const URSO_CORPO: Parte[] = [
  { c: [0, 0.3, 0], r: [0.28, 0.31, 0.26], fluxo: [0, -1, -0.2] },
  { c: [0.22, 0.3, 0.12], r: [0.08, 0.15, 0.08], rot: [0, 0, 0.5], fluxo: [0, -1, 0] },
  { c: [-0.22, 0.3, 0.12], r: [0.08, 0.15, 0.08], rot: [0, 0, -0.5], fluxo: [0, -1, 0] },
  { c: [0.18, 0.08, 0.15], r: [0.1, 0.08, 0.13], fluxo: [0, 0, -1] },
  { c: [-0.18, 0.08, 0.15], r: [0.1, 0.08, 0.13], fluxo: [0, 0, -1] },
];
const URSO_CAB: Parte[] = [
  { c: [0, 0, 0], r: [0.22, 0.2, 0.2], fluxo: [0, 0.2, -1], filtro: (u) => !(u.z > 0.72 && Math.abs(u.x) < 0.55 && u.y > -0.45 && u.y < 0.45) },
  { c: [0, -0.06, 0.15], r: [0.1, 0.075, 0.08], fluxo: [0, 0, -1], tam: 0.012, comp: 0.03, filtro: (u) => u.z < 0.85 },
  { c: [0.16, 0.16, -0.02], r: [0.075, 0.075, 0.05], fluxo: [0, 1, 0], tam: 0.012, comp: 0.035 },
  { c: [-0.16, 0.16, -0.02], r: [0.075, 0.075, 0.05], fluxo: [0, 1, 0], tam: 0.012, comp: 0.035 },
];
const corUrso = (p: THREE.Vector3, n: THREE.Vector3, k: number) => {
  const barriga = p.z > 0.1 && p.y < 0.5 && p.y > 0.1 && Math.abs(p.x) < 0.17;
  const c = new THREE.Color(barriga ? "#ffffff" : k > 0.75 ? "#cfe6ff" : "#eef6ff");
  return jit(c, k, 0.1);
};
const corUrsoCab = (p: THREE.Vector3, n: THREE.Vector3, k: number) => jit(new THREE.Color(k > 0.8 ? "#d4eaff" : "#f2f8ff"), k, 0.1);
export const Ursinho: React.FC<{ espirro?: number; cabeca?: number }> = ({ espirro = 0, cabeca = 0 }) => {
  const base = Mt("#d8e8f8", 0.95);
  return (
    <group>
      {URSO_CORPO.map((pt, i) => (
        <Esf key={i} p={pt.c} s={[pt.r[0] * 0.96, pt.r[1] * 0.96, pt.r[2] * 0.96]} r={pt.rot} m={base} />
      ))}
      <Revestimento tipo="pelo" partes={URSO_CORPO} cor={corUrso} tam={0.02} comp={0.065} inclina={0.55} densidade={4200} seed={2} rough={0.85} />
      {/* cristais de gelo nas costas */}
      {[-0.1, 0, 0.1].map((x, k) => (
        <mesh key={k} position={[x, 0.5 - Math.abs(x) * 0.6, -0.22]} rotation={[-0.7, 0, x * 3]} material={Mt("#9ff0ff", 0.05, "#4fd0ff", 1.4)} castShadow>
          <coneGeometry args={[0.035, 0.18 - Math.abs(x) * 0.4, 5]} />
        </mesh>
      ))}
      <group position={[0, 0.68, 0.04]} rotation={[cabeca - espirro * 0.45, 0, 0]}>
        <Esf s={[0.21, 0.19, 0.19]} m={base} />
        <Esf p={[0, -0.06, 0.15]} s={[0.095, 0.07, 0.075]} m={Mt("#f4faff", 0.9)} />
        <Revestimento tipo="pelo" partes={URSO_CAB} cor={corUrsoCab} tam={0.017} comp={0.05} inclina={0.5} densidade={5200} seed={3} rough={0.85} />
        {/* rosto liso e fofo na frente, olhos grandes */}
        <Esf p={[0, 0.01, 0.11]} s={[0.135, 0.115, 0.085]} m={Mt("#f6fbff", 0.85)} />
        {[-1, 1].map((s) => (
          <Olho key={s} p={[s * 0.075, 0.04, 0.18]} r={0.034} iris="#2a6aa8" sono={espirro > 0.6 ? 1 : 0} rotY={s * 0.25} />
        ))}
        <Esf p={[0, -0.035, 0.235]} s={[0.032, 0.022, 0.022]} m={Mt("#1a2a4a", 0.25)} />
        <Esf p={[-0.01, -0.028, 0.252]} s={0.007} m={Mt("#ffffff", 0.1, "#ffffff", 1)} seg={6} />
        <Esf p={[0, -0.075, 0.22]} s={[0.025, espirro > 0.6 ? 0.02 : 0.006, 0.01]} m={Mt("#5a2a3a", 0.6)} />
        {[-1, 1].map((s) => (
          <Esf key={`i${s}`} p={[s * 0.16, 0.16, 0.005]} s={[0.04, 0.045, 0.02]} m={Mt("#a8d8ff", 0.7)} />
        ))}
      </group>
    </group>
  );
};

// ===================== LOBO DE RAIO (em pé, ~1,6 m de comprimento; frente +z) =====================
const LOBO_CORPO: Parte[] = [
  { c: [0, 0.8, 0.28], r: [0.2, 0.26, 0.28], fluxo: [0, -0.4, -1] },
  { c: [0, 0.82, -0.08], r: [0.17, 0.19, 0.38], fluxo: [0, -0.2, -1] },
  { c: [0, 0.8, -0.42], r: [0.16, 0.19, 0.2], fluxo: [0, -0.3, -1] },
  { c: [0, 1.0, 0.5], r: [0.14, 0.19, 0.15], rot: [-0.6, 0, 0], fluxo: [0, -1, -0.3] },
];
const LOBO_JUBA: Parte[] = [
  { c: [0, 0.92, 0.42], r: [0.2, 0.24, 0.2], rot: [-0.5, 0, 0], fluxo: [0, -1, -0.5], filtro: (u) => u.z > -0.2 },
];
const LOBO_CAB: Parte[] = [
  { c: [0, 0, 0], r: [0.15, 0.14, 0.16], fluxo: [0, 0, -1] },
  { c: [0, -0.045, 0.19], r: [0.056, 0.05, 0.15], fluxo: [0, 0, -1], tam: 0.011, comp: 0.026, inclina: 0.2, filtro: (u) => u.z < 0.93 },
  { c: [0.12, 0, -0.02], r: [0.06, 0.1, 0.1], fluxo: [0, -1, -1] },
  { c: [-0.12, 0, -0.02], r: [0.06, 0.1, 0.1], fluxo: [0, -1, -1] },
];
const PERNA_F: Parte[] = [
  { c: [0, -0.12, 0], r: [0.075, 0.17, 0.085], fluxo: [0, -1, -0.2] },
  { c: [0, -0.42, 0.01], r: [0.045, 0.18, 0.05], fluxo: [0, -1, 0], tam: 0.014, comp: 0.035 },
];
const PERNA_T: Parte[] = [
  { c: [0, -0.1, -0.02], r: [0.09, 0.2, 0.13], fluxo: [0, -1, -0.2] },
  { c: [0, -0.42, -0.06], r: [0.045, 0.18, 0.05], rot: [0.25, 0, 0], fluxo: [0, -1, 0], tam: 0.014, comp: 0.035 },
];
const LOBO_RABO: Parte[] = [{ c: [0, 0, -0.26], r: [0.07, 0.07, 0.3], fluxo: [0, 0, -1], tam: 0.024, comp: 0.12, inclina: 0.35 }];
// listras de raio: zigue-zague nos flancos e nas costas
const listra = (p: THREE.Vector3) => {
  const z = p.z * 7 + Math.abs(((p.y * 10) % 2) - 1) * 0.9;
  return Math.abs(p.x) > 0.08 && p.y > 0.72 && ((z % 2) + 2) % 2 < 0.32;
};
const corLobo = (p: THREE.Vector3, n: THREE.Vector3, k: number) => {
  if (listra(p)) return new THREE.Color(1.4, 2.4, 2.8);
  const topo = n.y > 0.45 && p.y > 0.85;
  const barriga = n.y < -0.3;
  const c = new THREE.Color(barriga ? "#ffffff" : topo ? (k > 0.5 ? "#8e9cc0" : "#a8b6d4") : k > 0.7 ? "#d8e0f0" : "#eef2fa");
  return jit(c, k, 0.14);
};
const corLoboCab = (p: THREE.Vector3, n: THREE.Vector3, k: number) => {
  const topo = n.y > 0.35 && p.z < 0.1;
  return jit(new THREE.Color(topo ? "#9aa8c8" : "#f0f4fc"), k, 0.12);
};
const corPerna = (p: THREE.Vector3, n: THREE.Vector3, k: number) => jit(new THREE.Color(k > 0.6 ? "#e4eaf6" : "#f4f6fc"), k, 0.1);
const corRabo = (p: THREE.Vector3, n: THREE.Vector3, k: number) => jit(new THREE.Color(p.z < -0.4 ? "#ffffff" : "#aab8d8"), k, 0.12);
const Garra: React.FC<{ p: V3 }> = ({ p }) => (
  <group position={p}>
    {[-0.025, 0, 0.025].map((x, i) => (
      <mesh key={i} position={[x, 0, 0.05]} rotation={[1.2, 0, 0]} material={Mt("#2a2a34", 0.3)}>
        <coneGeometry args={[0.008, 0.035, 5]} />
      </mesh>
    ))}
  </group>
);
export const Lobo: React.FC<{ uiva?: number; passo?: number; brilho?: number }> = ({ uiva = 0, passo = 0, brilho = 1 }) => {
  const base = Mt("#c8d2e6", 0.9);
  const perna = (x: number, z: number, f: number, tras: boolean) => (
    <group position={[x, 0.66, z]} rotation={[Math.sin(passo + f) * 0.6, 0, 0]}>
      {(tras ? PERNA_T : PERNA_F).map((pt, i) => (
        <Esf key={i} p={pt.c} s={[pt.r[0] * 0.94, pt.r[1] * 0.94, pt.r[2] * 0.94]} r={pt.rot} m={base} seg={12} />
      ))}
      <Revestimento tipo="pelo" partes={tras ? PERNA_T : PERNA_F} cor={corPerna} tam={0.018} comp={0.05} inclina={0.4} densidade={5000} seed={tras ? 7 : 8} rough={0.8} />
      <Esf p={[0, -0.6, 0.03]} s={[0.055, 0.035, 0.075]} m={Mt("#dfe6f2", 0.9)} seg={10} />
      <Garra p={[0, -0.62, 0.06]} />
    </group>
  );
  const raio = Mt("#dffcff", 0.2, "#4fd8ff", 2.6 * brilho);
  return (
    <group>
      {LOBO_CORPO.map((pt, i) => (
        <Esf key={i} p={pt.c} s={[pt.r[0] * 0.95, pt.r[1] * 0.95, pt.r[2] * 0.95]} r={pt.rot} m={base} />
      ))}
      <Revestimento tipo="pelo" partes={LOBO_CORPO} cor={corLobo} tam={0.024} comp={0.085} inclina={0.32} densidade={3800} seed={5} rough={0.75} />
      <Revestimento tipo="pelo" partes={LOBO_JUBA} cor={corLoboCab} tam={0.03} comp={0.16} inclina={0.45} densidade={2600} seed={6} rough={0.75} />
      {/* raios de verdade correndo nos flancos */}
      {[-1, 1].map((s) => (
        <group key={s}>
          <Zigue pts={[[s * 0.17, 0.98, -0.5], [s * 0.19, 0.88, -0.36], [s * 0.18, 0.95, -0.22], [s * 0.2, 0.84, -0.06], [s * 0.19, 0.93, 0.08], [s * 0.215, 0.82, 0.24], [s * 0.2, 0.9, 0.38]]} m={raio} />
        </group>
      ))}
      {perna(0.11, 0.32, 0, false)}
      {perna(-0.11, 0.32, Math.PI, false)}
      {perna(0.12, -0.42, Math.PI, true)}
      {perna(-0.12, -0.42, 0, true)}
      {/* cabeça */}
      <group position={[0, 1.13, 0.62]} rotation={[-0.15 - uiva * 0.95, 0, 0]}>
        <Esf s={[0.145, 0.135, 0.155]} m={base} />
        <Esf p={[0, -0.045, 0.19]} s={[0.053, 0.047, 0.145]} m={Mt("#eef2fa", 0.85)} />
        <Revestimento tipo="pelo" partes={LOBO_CAB} cor={corLoboCab} tam={0.018} comp={0.05} inclina={0.32} densidade={5200} seed={9} rough={0.8} />
        <Esf p={[0, -0.022, 0.335]} s={[0.024, 0.019, 0.017]} m={Mt("#101018", 0.25)} seg={10} />
        {/* olhos de raio */}
        {[-1, 1].map((s) => (
          <group key={s}>
            <Olho p={[s * 0.068, 0.035, 0.122]} r={0.03} iris="#4fe0ff" brilho={2.5 * brilho} rotY={s * 0.45} />
            <mesh position={[s * 0.085, 0.17, -0.02]} rotation={[-0.15, 0, -s * 0.28]} material={Mt("#e8eef8", 0.8)} castShadow>
              <coneGeometry args={[0.055, 0.16, 4]} />
            </mesh>
            <mesh position={[s * 0.085, 0.165, -0.005]} rotation={[-0.15, 0, -s * 0.28]} material={Mt("#6a7aa0", 0.8)}>
              <coneGeometry args={[0.03, 0.11, 4]} />
            </mesh>
          </group>
        ))}
        {/* boca: mandíbula com dentes (abre ao uivar) */}
        <group position={[0, -0.082, 0.1]} rotation={[0.05 + uiva * 0.5, 0, 0]}>
          <Esf p={[0, 0.004, 0.085]} s={[0.035, 0.013, 0.1]} m={Mt("#c8d2e6", 0.85)} seg={10} />
          {uiva > 0.2 &&
            [-1, 1].map((s) => (
              <mesh key={s} position={[s * 0.03, 0.012, 0.15]} material={Mt("#ffffff", 0.3)}>
                <coneGeometry args={[0.008, 0.03, 5]} />
              </mesh>
            ))}
        </group>
        {uiva > 0.2 && (
          <>
            <Esf p={[0, -0.075, 0.2]} s={[0.04, 0.02 + uiva * 0.02, 0.06]} m={Mt("#5a1a2a", 0.7)} seg={10} />
            {[-1, 1].map((s) => (
              <mesh key={s} position={[s * 0.035, -0.06, 0.245]} rotation={[Math.PI, 0, 0]} material={Mt("#ffffff", 0.3)}>
                <coneGeometry args={[0.009, 0.035, 5]} />
              </mesh>
            ))}
          </>
        )}
      </group>
      {/* cauda peluda */}
      <group position={[0, 0.88, -0.6]} rotation={[-0.75 + Math.sin(passo * 2) * 0.15, 0, 0]}>
        <Esf p={[0, 0, -0.26]} s={[0.065, 0.065, 0.28]} m={base} seg={12} />
        <Revestimento tipo="pelo" partes={LOBO_RABO} cor={corRabo} densidade={4000} seed={10} rough={0.8} />
      </group>
    </group>
  );
};

// raio em zigue-zague (segmentos finos ligados)
const Zigue: React.FC<{ pts: V3[]; m: THREE.Material; w?: number }> = ({ pts, m, w = 0.012 }) => (
  <group>
    {pts.slice(1).map((b, i) => {
      const a = pts[i];
      const va = v(...a),
        vb = v(...b);
      const mid = va.clone().add(vb).multiplyScalar(0.5);
      const d = vb.clone().sub(va);
      const q = new THREE.Quaternion().setFromUnitVectors(v(0, 1, 0), d.clone().normalize());
      return (
        <mesh key={i} position={mid} quaternion={q} material={m}>
          <cylinderGeometry args={[w, w, d.length(), 5]} />
        </mesh>
      );
    })}
  </group>
);
// ===================== MORSA (~1,4 m; frente +z) =====================
const tPeleMorsa = () =>
  canvasTex("o-pele-morsa", 512, 512, (ctx, w, h) => {
    ctx.fillStyle = "#9a6448";
    ctx.fillRect(0, 0, w, h);
    const r = rng(14);
    for (let i = 0; i < 900; i++) {
      ctx.fillStyle = r() > 0.5 ? `rgba(255,210,180,${0.08 * r()})` : `rgba(60,25,15,${0.12 * r()})`;
      ctx.beginPath();
      ctx.arc(r() * w, r() * h, 3 + r() * 14, 0, 7);
      ctx.fill();
    }
    ctx.strokeStyle = "rgba(60,25,15,0.35)";
    for (let i = 0; i < 70; i++) {
      ctx.lineWidth = 1 + r() * 2;
      ctx.beginPath();
      const y = r() * h,
        x = r() * w;
      ctx.moveTo(x, y);
      ctx.quadraticCurveTo(x + 30, y + (r() - 0.5) * 12, x + 60 + r() * 40, y + (r() - 0.5) * 10);
      ctx.stroke();
    }
  });
let _morsa: THREE.MeshStandardMaterial | null = null;
const peleMorsa = () => (_morsa ??= new THREE.MeshStandardMaterial({ map: tPeleMorsa(), bumpMap: tPeleMorsa(), bumpScale: 2.5, roughness: 0.55 }));
const MORSA_BIGODE: Parte[] = [
  { c: [0.09, 0.85, 0.66], r: [0.1, 0.11, 0.1], fluxo: [0.3, -1, 0.4], filtro: (u) => u.z > 0.3 },
  { c: [-0.09, 0.85, 0.66], r: [0.1, 0.11, 0.1], fluxo: [-0.3, -1, 0.4], filtro: (u) => u.z > 0.3 },
];
const corBigode = (p: THREE.Vector3, n: THREE.Vector3, k: number) => jit(new THREE.Color("#e8d8b8"), k, 0.2);
export const Morsa: React.FC<{ olhos?: number; foge?: number }> = ({ olhos = 0.6, foge = 0 }) => {
  const pel = peleMorsa();
  const claro = Mt("#c98a64", 0.7);
  return (
    <group>
      <Esf p={[0, 0.5, -0.1]} s={[0.56, 0.5, 0.76]} m={pel} seg={28} />
      {/* dobras de gordura */}
      {[0.2, 0.36].map((z, i) => (
        <mesh key={i} position={[0, 0.62, z]} rotation={[Math.PI / 2 - 0.2, 0, 0]} scale={[1, 1, 0.8]} material={pel} castShadow>
          <torusGeometry args={[0.44 - i * 0.06, 0.05, 8, 24]} />
        </mesh>
      ))}
      <Esf p={[0, 0.95, 0.42]} s={[0.36, 0.33, 0.33]} m={pel} seg={24} />
      <Esf p={[0.09, 0.85, 0.66]} s={[0.13, 0.12, 0.12]} m={claro} />
      <Esf p={[-0.09, 0.85, 0.66]} s={[0.13, 0.12, 0.12]} m={claro} />
      <Revestimento tipo="espinho" partes={MORSA_BIGODE} cor={corBigode} tam={0.008} comp={0.06} inclina={0.9} densidade={2600} seed={11} rough={0.5} />
      <Esf p={[0, 0.94, 0.74]} s={[0.045, 0.03, 0.03]} m={Mt("#3a1e14", 0.4)} seg={10} />
      {[-1, 1].map((s) => (
        <group key={s}>
          <Olho p={[s * 0.16, 1.07, 0.64]} r={0.042} iris="#3a2010" sono={olhos} rotY={s * 0.35} />
          <mesh position={[s * 0.08, 0.6, 0.73]} rotation={[0.15, 0, s * 0.06]} material={Mt("#fff8ea", 0.3)} castShadow>
            <coneGeometry args={[0.04, 0.42, 10]} />
          </mesh>
          <Esf p={[s * 0.5, 0.14, 0.25]} r={[0.2 + Math.sin(foge * 20) * 0.5 * (foge > 0 ? 1 : 0), 0, s * 0.6]} s={[0.22, 0.04, 0.14]} m={pel} />
        </group>
      ))}
      <Esf p={[0.14, 0.08, -0.86]} r={[0, 0.4, 0]} s={[0.18, 0.04, 0.13]} m={pel} />
      <Esf p={[-0.14, 0.08, -0.86]} r={[0, -0.4, 0]} s={[0.18, 0.04, 0.13]} m={pel} />
    </group>
  );
};

// ===================== DEVORADOR DE INVERNO (gigante; ~11 unidades; frente +z) =====================
// corpo escuro com rachaduras azuis brilhando (como as de lava da referência), costelas de osso,
// cabeça com sorriso gigante de dentes, coroa de espinhos de gelo, garras de gelo.
const tRachas = () =>
  canvasTex("o-dev-rachas", 1024, 1024, (ctx, w, h) => {
    ctx.fillStyle = "#000";
    ctx.fillRect(0, 0, w, h);
    const r = rng(19);
    ctx.lineCap = "round";
    const galho = (x: number, y: number, a: number, len: number, lw: number, d: number) => {
      if (d > 5 || lw < 0.8) return;
      let px = x,
        py = y;
      for (let k = 0; k < 9; k++) {
        a += (r() - 0.5) * 0.9;
        const nx = px + Math.cos(a) * len,
          ny = py + Math.sin(a) * len;
        ctx.strokeStyle = "#ffffff";
        ctx.lineWidth = lw;
        ctx.beginPath();
        ctx.moveTo(px, py);
        ctx.lineTo(nx, ny);
        ctx.stroke();
        px = nx;
        py = ny;
        if (r() < 0.3) galho(px, py, a + (r() > 0.5 ? 1 : -1), len * 0.7, lw * 0.6, d + 1);
      }
    };
    for (let i = 0; i < 30; i++) galho(r() * w, r() * h, r() * 6.28, 22, 4.5, 0);
  });
const tCorpoDev = () =>
  canvasTex("o-dev-corpo", 512, 512, (ctx, w, h) => {
    ctx.fillStyle = "#0a0e1a";
    ctx.fillRect(0, 0, w, h);
    const r = rng(20);
    for (let i = 0; i < 1400; i++) {
      ctx.fillStyle = r() > 0.5 ? `rgba(90,120,170,${0.1 * r()})` : `rgba(0,0,0,${0.25 * r()})`;
      ctx.fillRect(r() * w, r() * h, 2 + r() * 10, 2 + r() * 10);
    }
  });
let _dev: THREE.MeshStandardMaterial | null = null;
const carneDev = () => (_dev ??= new THREE.MeshStandardMaterial({ map: tCorpoDev(), emissiveMap: tRachas(), emissive: new THREE.Color("#3fd0ff"), emissiveIntensity: 2.2, roughness: 0.75, bumpMap: tCorpoDev(), bumpScale: 2, color: "#7a8aa8" }));
const tOsso = () =>
  canvasTex("o-osso2", 256, 256, (ctx, w, h) => {
    const g = ctx.createLinearGradient(0, 0, w, h);
    g.addColorStop(0, "#f2f6ff");
    g.addColorStop(1, "#c8d6ea");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
    const r = rng(8);
    ctx.strokeStyle = "rgba(60,90,140,0.35)";
    for (let i = 0; i < 30; i++) {
      ctx.lineWidth = 1 + r() * 2;
      ctx.beginPath();
      let x = r() * w,
        y = r() * h;
      ctx.moveTo(x, y);
      for (let k = 0; k < 5; k++) {
        x += (r() - 0.5) * 40;
        y += (r() - 0.5) * 40;
        ctx.lineTo(x, y);
      }
      ctx.stroke();
    }
  });
let _osso: THREE.MeshStandardMaterial | null = null;
const osso = () => (_osso ??= new THREE.MeshStandardMaterial({ map: tOsso(), roughness: 0.35 }));
const geloM = () => Mt("#bff4ff", 0.05, "#3fb8ff", 0.7);
const dente = () => Mt("#fbfdff", 0.25, "#ffffff", 0.35);
const fogoAz = (i = 3) => Mt("#d8f4ff", 0.2, "#3fa8ff", i);
const ChamaAz: React.FC<{ p: V3; s?: number; t: number; i?: number }> = ({ p, s = 1, t, i = 4 }) => (
  <group position={p} scale={s}>
    {[0, 1, 2].map((k) => (
      <mesh key={k} position={[Math.sin(t * 9 + k) * 0.06, 0.15 + k * 0.12, 0]} scale={[1 - k * 0.25, 1 + 0.25 * Math.sin(t * 13 + k * 2), 1 - k * 0.25]} material={fogoAz(i - k)}>
        <coneGeometry args={[0.22, 0.6, 7]} />
      </mesh>
    ))}
    <Esf s={0.22} m={fogoAz(i + 1)} seg={10} sombra={false} />
  </group>
);
// placas de gelo nos ombros e antebraços
const DEV_PLACAS_OMBRO: Parte[] = [{ c: [0, 0.1, 0], r: [0.72, 0.62, 0.66], fluxo: [0, -1, 0], filtro: (u) => u.y > -0.3 }];
const DEV_PLACAS_BRACO: Parte[] = [{ c: [0, -3.6, 0], r: [0.32, 1.0, 0.32], fluxo: [0, -1, 0], filtro: (u) => u.z < 0.4 }];
const corPlaca = (p: THREE.Vector3, n: THREE.Vector3, k: number) => jit(new THREE.Color(k > 0.6 ? "#bfeaff" : "#e2f6ff"), k, 0.2);
export const Devorador: React.FC<{ t: number; boca?: number; bracoE?: number; bracoD?: number; inclina?: number; fogo?: number }> = ({ t, boca = 0, bracoE = 0, bracoD = 0, inclina = 0, fogo = 1 }) => {
  const carne = carneDev();
  carne.emissiveIntensity = (1.6 + Math.sin(t * 3) * 0.3) * fogo;
  const os = osso();
  const espinhosCoroa = useMemo(() => {
    const r = rng(23);
    return Array.from({ length: 16 }, (_, i) => {
      const a = -Math.PI * 0.9 + (i / 15) * Math.PI * 1.8;
      return { a, l: 1.4 + r() * 1.4, inc: 0.5 + r() * 0.5, w: 0.12 + r() * 0.08 };
    });
  }, []);
  const braco = (s: number, ang: number) => (
    <group position={[s * 1.75, 7.5, 0]} rotation={[ang, 0, s * 0.3]}>
      <Esf s={0.62} m={carne} />
      <Revestimento tipo="escama" partes={DEV_PLACAS_OMBRO} cor={corPlaca} tam={0.26} inclina={0.35} densidade={60} seed={30 + s} rough={0.1} emissivo="#3fb8ff" emissivoI={0.35} />
      {[0, 1, 2].map((k) => (
        <mesh key={k} position={[s * 0.3, 0.5 + k * 0.1, -0.2 + k * 0.18]} rotation={[-0.3, 0, -s * (0.3 + k * 0.28)]} material={geloM()} castShadow>
          <coneGeometry args={[0.16, 1.3 - k * 0.25, 5]} />
        </mesh>
      ))}
      <mesh position={[0, -1.25, 0]} material={carne} castShadow>
        <capsuleGeometry args={[0.32, 1.9, 6, 12]} />
      </mesh>
      <Esf p={[0, -2.45, 0]} s={0.34} m={os} />
      <group position={[0, -2.45, 0]} rotation={[-0.5, 0, 0]}>
        <mesh position={[0, -1.15, 0]} material={carne} castShadow>
          <capsuleGeometry args={[0.26, 1.8, 6, 12]} />
        </mesh>
        <group position={[0, 2.45, 0]}>
          <Revestimento tipo="escama" partes={DEV_PLACAS_BRACO} cor={corPlaca} tam={0.2} inclina={0.3} densidade={70} seed={33 + s} rough={0.1} emissivo="#3fb8ff" emissivoI={0.35} />
        </group>
        {/* mão com 4 garras de gelo */}
        <Esf p={[0, -2.35, 0]} s={[0.36, 0.28, 0.3]} m={carne} />
        {[-1.5, -0.5, 0.5, 1.5].map((k) => (
          <group key={k} position={[k * 0.14, -2.5, 0.12]} rotation={[0.5, 0, k * 0.12]}>
            <mesh position={[0, -0.45, 0]} rotation={[Math.PI, 0, 0]} material={geloM()} castShadow>
              <coneGeometry args={[0.07, 0.95, 6]} />
            </mesh>
          </group>
        ))}
      </group>
    </group>
  );
  // sorriso: dentes em curva, fileira de cima e de baixo se encaixando
  const dentes = (cima: boolean) =>
    Array.from({ length: 19 }, (_, i) => {
      const x = (i - 9) * 0.1;
      const y = 0.3 * x * x;
      const z = 1.12 - x * x * 0.5;
      const tam = (0.3 - Math.abs(i - 9) * 0.012) * (cima ? 1 : 0.85);
      return (
        <mesh key={i} position={[x + (cima ? 0 : 0.05), cima ? y + 0.03 : y - 0.03, z]} rotation={[cima ? Math.PI - 0.15 : 0.15, 0, 0]} material={dente()} castShadow>
          <coneGeometry args={[0.05, tam, 5]} />
        </mesh>
      );
    });
  return (
    <group rotation={[inclina, 0, 0]}>
      {/* tronco em V: peito largo, cintura fina, corcunda */}
      <Esf p={[0, 6.7, -0.15]} s={[1.95, 1.45, 1.15]} m={carne} seg={28} />
      <Esf p={[0, 7.3, -0.55]} s={[1.3, 0.9, 0.9]} m={carne} seg={20} />
      <Esf p={[0, 5.1, -0.05]} s={[0.95, 1.1, 0.72]} m={carne} seg={20} />
      <Esf p={[0, 4.0, -0.05]} s={[1.05, 0.7, 0.8]} m={carne} seg={20} />
      {/* espinhos de gelo nas costas */}
      {[0, 1, 2, 3, 4, 5].map((k) => (
        <mesh key={k} position={[0, 7.8 - k * 0.55, -1.05 + k * 0.08]} rotation={[-1.1 + k * 0.08, 0, 0]} material={geloM()} castShadow>
          <coneGeometry args={[0.18, 1.3 - k * 0.12, 5]} />
        </mesh>
      ))}
      {/* costelas de osso por cima */}
      {[0, 1, 2, 3, 4].map((k) => (
        <group key={k} position={[0, 7.0 - k * 0.42, 0.55 - k * 0.06]}>
          {[-1, 1].map((s) => (
            <mesh key={s} rotation={[Math.PI / 2, 0, s > 0 ? -0.25 : Math.PI + 0.25]} material={os} castShadow>
              <torusGeometry args={[1.15 - k * 0.12, 0.09, 6, 16, Math.PI * 0.75]} />
            </mesh>
          ))}
        </group>
      ))}
      <mesh position={[0, 6.2, 1.05]} material={os} castShadow>
        <boxGeometry args={[0.2, 2.2, 0.14]} />
      </mesh>
      {/* coração de fogo azul */}
      <ChamaAz p={[0, 5.8, 0.7]} s={1.4 * fogo} t={t} i={4} />
      <pointLight position={[0, 5.8, 2.0]} color="#4fb8ff" intensity={140 * fogo} distance={20} decay={2} />
      {braco(-1, bracoE)}
      {braco(1, bracoD)}
      {/* pescoço curto e grosso (cabeça baixa, à frente dos ombros) */}
      <mesh position={[0, 8.05, 0.2]} rotation={[0.35, 0, 0]} material={carne} castShadow>
        <cylinderGeometry args={[0.55, 0.8, 0.9, 12]} />
      </mesh>
      {/* cabeça */}
      <group position={[0, 8.75, 0.55]} rotation={[-0.05 + Math.sin(t * 0.7) * 0.03 - boca * 0.2, Math.sin(t * 0.4) * 0.08, 0]}>
        {/* crânio + maxilar largo */}
        <Esf p={[0, 0.72, -0.1]} s={[0.95, 0.82, 0.92]} m={carne} seg={28} />
        <Esf p={[0, 0.12, 0.2]} s={[1.18, 0.55, 0.9]} m={carne} seg={28} />
        {/* maçãs do rosto de osso */}
        {[-1, 1].map((s) => (
          <mesh key={s} position={[s * 0.78, 0.42, 0.62]} rotation={[0, s * 0.5, s * 0.3]} scale={[0.28, 0.14, 0.2]} material={os} castShadow>
            <sphereGeometry args={[1, 10, 8]} />
          </mesh>
        ))}
        {/* coroa de espinhos (tentáculos) em dois segmentos curvos */}
        {espinhosCoroa.map((e, i) => (
          <group key={i} position={[Math.sin(e.a) * 0.75, 1.1 + Math.cos(e.a) * 0.2, -0.3 - Math.cos(e.a) * 0.3]} rotation={[-e.inc, 0, -Math.sin(e.a) * 1.0]}>
            <mesh position={[0, e.l * 0.3, 0]} material={i % 2 ? carne : geloM()} castShadow>
              <cylinderGeometry args={[e.w * 0.6, e.w, e.l * 0.6, 6]} />
            </mesh>
            <group position={[0, e.l * 0.6, 0]} rotation={[-0.5, 0, -Math.sin(e.a) * 0.4]}>
              <mesh position={[0, e.l * 0.35, 0]} material={geloM()} castShadow>
                <coneGeometry args={[e.w * 0.6, e.l * 0.7, 6]} />
              </mesh>
            </group>
          </group>
        ))}
        {/* olhos: fendas bravas de luz azul em órbitas fundas */}
        {[-1, 1].map((s) => (
          <group key={s}>
            <mesh position={[s * 0.4, 0.76, 0.74]} rotation={[0, s * 0.25, s * 0.32]} scale={[0.32, 0.17, 0.12]} material={Mt("#010208", 0.9)}>
              <sphereGeometry args={[1, 14, 10]} />
            </mesh>
            <mesh position={[s * 0.4, 0.76, 0.84]} rotation={[0, s * 0.25, s * 0.32]} scale={[0.24, 0.07, 0.05]} material={Mt("#ffffff", 0.1, "#9fe8ff", 9)}>
              <sphereGeometry args={[1, 12, 8]} />
            </mesh>
            <ChamaAz p={[s * 0.45, 0.85, 0.82]} s={0.32 * fogo} t={t + s} i={5} />
            <mesh position={[s * 0.4, 0.97, 0.8]} rotation={[0.25, 0, s * 0.42]} material={carne} castShadow>
              <boxGeometry args={[0.62, 0.12, 0.2]} />
            </mesh>
          </group>
        ))}
        {/* sorriso gigante: boca que brilha por dentro e duas fileiras de dentes */}
        <mesh position={[0, 0.16 - boca * 0.14, 0.82]} scale={[0.96, 0.15 + boca * 0.34, 0.28]} material={Mt("#020812", 0.9, "#1a5aa8", 0.55)}>
          <sphereGeometry args={[1, 24, 12]} />
        </mesh>
        <group position={[0, 0.2, -0.02]}>{dentes(true)}</group>
        <group position={[0, 0.1 - boca * 0.32, -0.02]}>{dentes(false)}</group>
        <pointLight position={[0, 0.5, 1.9]} color="#4fb8ff" intensity={45 * fogo} distance={9} decay={2} />
      </group>
      {/* pernas (saem do lago) */}
      {[-1, 1].map((s) => (
        <group key={s} position={[s * 0.62, 3.6, -0.1]}>
          <mesh position={[0, -1.2, 0]} material={carne} castShadow>
            <capsuleGeometry args={[0.36, 2.0, 6, 12]} />
          </mesh>
          <Esf p={[0, -2.5, 0.1]} s={0.36} m={os} />
          <mesh position={[0, -3.8, 0]} material={carne} castShadow>
            <capsuleGeometry args={[0.3, 2.0, 6, 12]} />
          </mesh>
        </group>
      ))}
    </group>
  );
};

// ===================== PASSARINHO (filhote; ~0,42 m) =====================
const PASSA_CORPO: Parte[] = [{ c: [0, 0.21, 0], r: [0.2, 0.2, 0.19], fluxo: [0, -0.6, -1], filtro: (u) => !(u.z > 0.6 && u.y > -0.1 && u.y < 0.75 && Math.abs(u.x) < 0.62) }];
const PASSA_ASA: Parte[] = [{ c: [0, 0, 0], r: [0.07, 0.04, 0.11], fluxo: [0, -0.3, -1], tam: 0.03, inclina: 0.15 }];
const corPassa = (p: THREE.Vector3, n: THREE.Vector3, k: number) => {
  const barriga = n.z > 0.3 && p.y < 0.22;
  return jit(new THREE.Color(barriga ? "#ffffff" : p.y > 0.3 ? "#f4faff" : k > 0.7 ? "#dcefff" : "#eef8ff"), k, 0.1);
};
const corAsaP = (p: THREE.Vector3, n: THREE.Vector3, k: number) => jit(new THREE.Color(k > 0.5 ? "#a8d8ff" : "#c8e8ff"), k, 0.15);
export const Passarinho: React.FC<{ sono?: number; boceja?: number; asas?: number; brilho?: number }> = ({ sono = 0.7, boceja = 0, asas = 0, brilho = 0 }) => {
  const base = Mt("#e4f2ff", 0.9, brilho > 0 ? "#9fe6ff" : undefined, brilho);
  return (
    <group>
      <Esf p={[0, 0.21, 0]} s={[0.19, 0.19, 0.18]} m={base} />
      <Revestimento tipo="pena" partes={PASSA_CORPO} cor={corPassa} tam={0.024} inclina={0.35} densidade={7000} seed={12} rough={0.9} emissivo={brilho > 0 ? "#9fe6ff" : undefined} emissivoI={brilho * 0.6} />
      {/* rosto liso e fofo */}
      <Esf p={[0, 0.26, 0.105]} s={[0.13, 0.11, 0.09]} m={Mt("#f8fcff", 0.85)} />
      {[-1, 1].map((s) => (
        <group key={s}>
          <group position={[s * 0.19, 0.2, -0.01]} rotation={[0, 0, s * (0.35 + asas)]}>
            <group position={[s * 0.05, -0.02, 0]}>
              <Esf s={[0.065, 0.035, 0.1]} m={Mt("#bfe0ff", 0.9)} />
              <Revestimento tipo="pena" partes={PASSA_ASA} cor={corAsaP} densidade={9000} seed={13 + s} rough={0.9} />
            </group>
          </group>
          <Olho p={[s * 0.065, 0.285, 0.17]} r={0.03} iris="#3a7ac8" sono={sono} rotY={s * 0.3} />
          <mesh position={[s * 0.045, 0.0, 0.05]} material={Mt("#ff9a3a", 0.6)}>
            <cylinderGeometry args={[0.012, 0.012, 0.06, 5]} />
          </mesh>
          {/* bochechas rosadas */}
          <Esf p={[s * 0.1, 0.22, 0.165]} s={[0.025, 0.015, 0.01]} m={Mt("#ffb8c8", 0.8)} seg={8} />
        </group>
      ))}
      {/* bico */}
      <mesh position={[0, 0.235 + boceja * 0.02, 0.2]} rotation={[Math.PI / 2 - boceja * 0.5, 0, 0]} material={Mt("#ffc04a", 0.4, "#ff9a2a", 0.4)}>
        <coneGeometry args={[0.032, 0.065, 6]} />
      </mesh>
      <mesh position={[0, 0.215 - boceja * 0.02, 0.195]} rotation={[Math.PI / 2 + boceja * 0.5, 0, 0]} material={Mt("#e8902a", 0.45)}>
        <coneGeometry args={[0.026, 0.05, 6]} />
      </mesh>
      {/* topete de penas brilhantes */}
      {[-1, 0, 1].map((k) => (
        <mesh key={k} position={[k * 0.025, 0.42, 0.0]} rotation={[-0.4, 0, k * 0.45]} material={Mt("#bff6ff", 0.3, "#5fd8ff", 1 + brilho)}>
          <coneGeometry args={[0.018, 0.1, 5]} />
        </mesh>
      ))}
    </group>
  );
};

// ===================== FÊNIX DE GELO (asas de luz; envergadura ~2,6 x escala) =====================
const FENIX_CORPO: Parte[] = [
  { c: [0, 0.2, 0], r: [0.12, 0.13, 0.34], fluxo: [0, -0.1, -1] },
  { c: [0, 0.33, 0.25], r: [0.06, 0.13, 0.06], rot: [0.5, 0, 0], fluxo: [0, -0.5, -1] },
  { c: [0, 0.42, 0.3], r: [0.09, 0.085, 0.1], fluxo: [0, 0, -1], tam: 0.016 },
];
const corFenix = (p: THREE.Vector3, n: THREE.Vector3, k: number) => {
  const c = new THREE.Color(p.y > 0.3 || n.y > 0.4 ? "#eafaff" : k > 0.5 ? "#a8ecff" : "#c8f4ff");
  return jit(c, k, 0.15);
};
// asa: fileiras de penas (coberteiras, secundárias, primárias) que brilham (cor > 1 = luz)
type Pena = { m: THREE.Matrix4; c: THREE.Color };
function penasAsa(): Pena[] {
  const out: Pena[] = [];
  const r = rng(29);
  const S = 1.15;
  const fileiras = [
    { n: 26, l0: 0.2, l1: 0.26, z: 0.0, w: 0.13, cor: ["#f0fcff", "#c8f6ff"] },
    { n: 22, l0: 0.38, l1: 0.5, z: -0.07, w: 0.15, cor: ["#a8f4ff", "#6affd8"] },
    { n: 18, l0: 0.55, l1: 0.95, z: -0.12, w: 0.17, cor: ["#6affc8", "#c08aff"] },
  ];
  fileiras.forEach((f, fi) => {
    for (let i = 0; i < f.n; i++) {
      const u = (i + 0.5) / f.n;
      const x = u * S;
      // as primárias ficam só na ponta e abrem em leque
      const uu = fi === 2 ? 0.45 + u * 0.55 : u;
      const xx = fi === 2 ? uu * S : x;
      const L = (f.l0 + (f.l1 - f.l0) * (fi === 2 ? u : Math.sin(u * Math.PI))) * (0.92 + r() * 0.16);
      const ang = fi === 2 ? -0.15 - u * 0.9 : -0.05 - u * 0.35; // gira para fora (para +x)
      const d = v(Math.sin(-ang), 0, -Math.cos(ang)).normalize(); // aponta para trás
      const Y = d;
      const Z = v(0, 1, 0);
      const X = new THREE.Vector3().crossVectors(Y, Z).normalize();
      const m = new THREE.Matrix4().makeBasis(X.multiplyScalar(f.w), Y.clone().multiplyScalar(L), Z.multiplyScalar(f.w));
      m.setPosition(xx, 0.004 * (2 - fi) + (r() - 0.5) * 0.004, f.z + Math.sin(u * Math.PI) * 0.03);
      const c = new THREE.Color(f.cor[0]).lerp(new THREE.Color(f.cor[1]), fi === 2 ? u : u * 0.5).multiplyScalar(1.5);
      out.push({ m, c });
    }
  });
  return out;
}
const AsaLuz: React.FC<{ s: number; ang: number; brilho: number }> = ({ s, ang, brilho }) => {
  const dados = useMemo(() => penasAsa(), []);
  const mat = useMemo(() => new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.DoubleSide, toneMapped: false, transparent: true, opacity: 0.95 }), []);
  mat.opacity = Math.min(1, 0.4 + brilho * 0.6);
  const geo = useMemo(() => {
    const shape = new THREE.Shape();
    shape.moveTo(0, -0.05);
    shape.bezierCurveTo(0.6, 0.1, 0.5, 0.7, 0, 1);
    shape.bezierCurveTo(-0.5, 0.7, -0.6, 0.1, 0, -0.05);
    const g = new THREE.ShapeGeometry(shape, 6);
    const p = g.getAttribute("position");
    const cols: number[] = [];
    for (let i = 0; i < p.count; i++) {
      const y = p.getY(i),
        x = p.getX(i);
      p.setZ(i, -0.15 * x * x);
      const k = 0.65 + 0.5 * y - 0.25 * Math.abs(x);
      cols.push(k, k, k);
    }
    g.setAttribute("color", new THREE.Float32BufferAttribute(cols, 3));
    return g;
  }, []);
  const ref = React.useRef<THREE.InstancedMesh>(null);
  React.useLayoutEffect(() => {
    const im = ref.current!;
    dados.forEach((d, i) => {
      im.setMatrixAt(i, d.m);
      im.setColorAt(i, d.c.clone().multiplyScalar(0.6 + brilho * 0.6));
    });
    im.instanceMatrix.needsUpdate = true;
    if (im.instanceColor) im.instanceColor.needsUpdate = true;
  });
  return (
    <group position={[s * 0.1, 0.28, 0.05]} rotation={[0, 0, s * ang]} scale={[s, 1, 1]}>
      {/* osso da asa coberto de penas pequenas */}
      <mesh position={[0.55, 0, 0.02]} rotation={[0, 0, Math.PI / 2]} material={Mt("#e8faff", 0.3, "#7fd8ff", 0.6)}>
        <capsuleGeometry args={[0.035, 1.05, 4, 8]} />
      </mesh>
      <instancedMesh ref={ref} args={[geo, mat, dados.length]} />
    </group>
  );
};
const RABO: { a: number; l: number }[] = [-0.3, -0.15, 0, 0.15, 0.3].map((a, i) => ({ a, l: 1.0 + (2 - Math.abs(i - 2)) * 0.25 }));
export const Fenix: React.FC<{ t: number; bate?: number; brilho?: number }> = ({ t, bate = 0, brilho = 1 }) => {
  const corpo = Mt("#d8f4ff", 0.35, "#7fd8ff", 0.5 * brilho);
  const cauda = useMemo(() => new THREE.MeshBasicMaterial({ color: new THREE.Color(0.8, 2.2, 2.0), side: THREE.DoubleSide, toneMapped: false, transparent: true, opacity: 0.85 }), []);
  return (
    <group>
      <Esf p={[0, 0.2, 0]} s={[0.115, 0.125, 0.32]} m={corpo} />
      <Esf p={[0, 0.33, 0.25]} s={[0.055, 0.12, 0.055]} r={[0.5, 0, 0]} m={corpo} />
      <Esf p={[0, 0.42, 0.3]} s={[0.085, 0.08, 0.095]} m={corpo} />
      <Revestimento tipo="pena" partes={FENIX_CORPO} cor={corFenix} tam={0.022} inclina={0.04} densidade={4200} seed={15} rough={0.3} emissivo="#5fd8ff" emissivoI={0.5 * brilho} />
      {/* cabeça: bico dourado, olhos de luz, crista */}
      <group position={[0, 0.42, 0.3]}>
        <mesh position={[0, -0.015, 0.12]} rotation={[Math.PI / 2 + 0.2, 0, 0]} material={Mt("#ffd27a", 0.3, "#ffb03a", 0.8, 0.3)}>
          <coneGeometry args={[0.025, 0.1, 6]} />
        </mesh>
        {[-1, 1].map((s) => (
          <group key={s}>
            <Esf p={[s * 0.05, 0.015, 0.07]} s={[0.018, 0.012, 0.012]} m={Mt("#ffffff", 0.1, "#bff6ff", 5)} seg={8} sombra={false} />
          </group>
        ))}
        {[0, 1, 2, 3, 4].map((k) => (
          <mesh key={k} position={[(k - 2) * 0.012, 0.08, -0.03 - k * 0.02]} rotation={[-0.9 - k * 0.18, 0, (k - 2) * 0.12]} material={cauda}>
            <planeGeometry args={[0.04, 0.26 - Math.abs(k - 2) * 0.04]} />
          </mesh>
        ))}
      </group>
      <AsaLuz s={1} ang={0.15 + Math.sin(bate) * 0.75} brilho={brilho} />
      <AsaLuz s={-1} ang={0.15 + Math.sin(bate) * 0.75} brilho={brilho} />
      {/* cauda longa de luz */}
      {RABO.map((p, k) => (
        <mesh key={k} position={[p.a * 0.25, 0.14, -0.3 - p.l * 0.45]} rotation={[-Math.PI / 2 + 0.15 + Math.sin(t * 2 + k) * 0.06, 0, p.a]} material={cauda}>
          <planeGeometry args={[0.08, p.l]} />
        </mesh>
      ))}
      <pointLight position={[0, 0.4, 0.2]} color="#9ff6ff" intensity={6 * brilho} distance={4} decay={2} />
    </group>
  );
};
