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
const Olho: React.FC<{ p: V3; r: number; iris?: string; brilho?: number; sono?: number; rotY?: number; bravo?: number; pele?: string }> = ({ p, r, iris = "#3a2a1e", brilho = 0, sono = 0, rotY = 0, bravo = 0, pele = "#e8f2ff" }) => (
  <group position={p} rotation={[0, rotY, 0]}>
    <Esf s={r} m={Mt("#f8fbff", 0.15)} seg={14} />
    <Esf p={[0, 0, r * 0.55]} s={[r * 0.72, r * 0.72, r * 0.5]} m={Mt(iris, 0.2, brilho > 0 ? iris : undefined, brilho)} seg={14} sombra={false} />
    <Esf p={[0, 0, r * 0.82]} s={[r * 0.32, r * 0.42, r * 0.25]} m={Mt("#050508", 0.1)} seg={10} sombra={false} />
    <Esf p={[-r * 0.3, r * 0.32, r * 0.95]} s={r * 0.18} m={Mt("#ffffff", 0.1, "#ffffff", 1.5)} seg={8} sombra={false} />
    <Esf p={[r * 0.25, -r * 0.2, r * 0.97]} s={r * 0.08} m={Mt("#ffffff", 0.1, "#ffffff", 1.5)} seg={6} sombra={false} />
    {/* pálpebra (sono) e sobrancelha brava */}
    {sono > 0 && (
      <group rotation={[(sono - 0.5) * 2.7, 0, 0]}>
        <mesh material={Mt(pele, 0.75)}>
          <sphereGeometry args={[r * 1.27, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2]} />
        </mesh>
        <mesh rotation={[Math.PI / 2, 0, 0]} material={Mt("#2a1a1a", 0.8)}>
          <torusGeometry args={[r * 1.26, r * 0.06, 6, 28]} />
        </mesh>
      </group>
    )}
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
          <Olho p={[s * 0.16, 1.07, 0.64]} r={0.042} iris="#3a2010" pele="#8a5238" sono={olhos} rotY={s * 0.35} />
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

export { Devorador } from "./devorador";
export { Fenix } from "./fenix";

// ===================== PASSARINHO (filhote; ~0,42 m) =====================
const PASSA_CORPO: Parte[] = [{ c: [0, 0.21, 0], r: [0.2, 0.2, 0.19], fluxo: [0, -1, -0.12], filtro: (u) => !(u.z > 0.7 && Math.abs(u.x) < 0.2 && u.y > -0.05 && u.y < 0.36) }];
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
      {[-1, 1].map((s) => (
        <group key={s}>
          <group position={[s * 0.19, 0.2, -0.01]} rotation={[0, 0, s * (0.35 + asas)]}>
            <group position={[s * 0.05, -0.02, 0]}>
              <Esf s={[0.065, 0.035, 0.1]} m={Mt("#bfe0ff", 0.9)} />
              <Revestimento tipo="pena" partes={PASSA_ASA} cor={corAsaP} densidade={9000} seed={13 + s} rough={0.9} />
            </group>
          </group>
          <Olho p={[s * 0.078, 0.285, 0.158]} r={0.042} iris="#2f8ae0" sono={sono} rotY={s * 0.42} pele="#f2f9ff" />
          <mesh position={[s * 0.045, 0.0, 0.05]} material={Mt("#ff9a3a", 0.6)}>
            <cylinderGeometry args={[0.012, 0.012, 0.06, 5]} />
          </mesh>
          {/* bochechas rosadas */}
          <Esf p={[s * 0.118, 0.215, 0.158]} s={[0.026, 0.016, 0.012]} m={Mt("#ffb8c8", 0.8)} seg={8} />
        </group>
      ))}
      {/* bico */}
      <mesh position={[0, 0.245 + boceja * 0.02, 0.215]} rotation={[Math.PI / 2 - boceja * 0.5, 0, 0]} material={Mt("#ffc04a", 0.4, "#ff9a2a", 0.4)}>
        <coneGeometry args={[0.032, 0.065, 6]} />
      </mesh>
      <mesh position={[0, 0.222 - boceja * 0.02, 0.21]} rotation={[Math.PI / 2 + boceja * 0.5, 0, 0]} material={Mt("#e8902a", 0.45)}>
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

