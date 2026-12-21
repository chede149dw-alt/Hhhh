// Kit para escrever os planos: tempos da voz, câmera, poses, falas e o insert da bússola.
import * as THREE from "three";
import React from "react";
import tempo from "./tempo.json";
import { Boneco, Pose, ESCALA } from "../Boneco";
import { Bussola } from "../Bussola";
import { elencoFilme } from "./personagens";
import { Expr, Boca } from "../lib/rosto";
import { clamp, lerp, smooth, smoother, V3, mix3 } from "../lib/util";

export const FPS = 30;
export { clamp, lerp, smooth, smoother, mix3 };
export type { V3, Pose, Expr };

type Pal = { c: string; i: number; w: string; t: number };
const PAL = (tempo as { palavras: Pal[] }).palavras;
const CLI = (tempo as { clipes: { id: string; ini: number; fim: number }[] }).clipes;
export const TOTAL = (tempo as { total: number }).total;
const norm = (s: string) =>
  s
    .toLowerCase()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/[^a-z0-9]/g, "");
// tempo (s) da n-ésima ocorrência da palavra no clipe
export function W(clip: string, palavra: string, n = 1): number {
  const alvo = norm(palavra);
  let k = 0;
  for (const p of PAL) {
    if (p.c !== clip) continue;
    if (norm(p.w) === alvo && ++k === n) return p.t;
  }
  throw new Error(`palavra não achada: ${clip} ${palavra} ${n}`);
}
export function C(clip: string) {
  const c = CLI.find((x) => x.id === clip);
  if (!c) throw new Error(`clipe ${clip}`);
  return c;
}

// boca mexendo enquanto o clipe toca (sílabas ~ 4,5 Hz, com variação)
export function fala(s: number, clips: string[], base: Boca = "reta"): Boca {
  for (const id of clips) {
    const c = C(id);
    if (s >= c.ini + 0.05 && s <= c.fim - 0.1) {
      const k = Math.sin(s * 2 * Math.PI * 4.3) + 0.6 * Math.sin(s * 2 * Math.PI * 7.1 + 1);
      return k > 0.55 ? "aberta" : k > -0.3 ? "o" : "reta";
    }
  }
  return base;
}

// caminhada: fase em rad
export function andar(fase: number, amp = 0.6, bracos = 0.7): Pose {
  const s = Math.sin(fase);
  return { pernaE: s * amp, pernaD: -s * amp, bracoE: -s * amp * bracos, bracoD: s * amp * bracos };
}
export const ponta = (fase: number): Pose => ({ ...andar(fase, 0.35, 0.3), bracoE: -0.9, bracoD: -0.9, bracoEz: 0.5, bracoDz: 0.5, tronco: 0.25 });

// ---------- atores ----------
export type AtorProps = {
  k: string;
  p: V3;
  r?: number;
  pose?: Pose;
  e?: Expr;
  largura?: number;
  pele?: string;
  naMao?: React.ReactNode;
  naMaoE?: React.ReactNode;
  escala?: number;
  bob?: number;
};
const EXPR0: Expr = { olhos: "normal", boca: "reta", sob: "normal" };
export const GUARD_E: Partial<Expr> = { barba: "#eceae6", sobCor: "#f2f0ea", sobGrossa: true };
export const Ator: React.FC<AtorProps> = ({ k, p, r = 0, pose, e, largura, pele, naMao, naMaoE, escala, bob = 0 }) => {
  const c = elencoFilme()[k];
  const ex = { ...EXPR0, ...(k.startsWith("guard") ? GUARD_E : {}), ...(e ?? {}) } as Expr;
  return <Boneco spec={c} expr={ex} pose={pose} position={[p[0], p[1] + bob, p[2]]} rotY={r} largura={largura ?? (k.startsWith("tiao") || k === "paiTiao" ? 1.12 : 1)} pele={pele} naMao={naMao} naMaoE={naMaoE} escala={escala} />;
};
// altura do centro da cabeça acima dos pés (boneco em pé)
export const CAB = 4.66 * ESCALA;
export const cabeca = (p: V3, esc = 1): V3 => [p[0], p[1] + CAB * esc, p[2]];

// ---------- câmera ----------
export type CamF = { pos: V3; look: V3; fov: number; roll?: number; foco?: V3 | null; bokeh?: number; yaw?: number };
// órbita ao redor de um alvo: ângulo (rad, 0 = câmera em +z do alvo), distância, altura relativa
export function orbita(alvo: V3, ang: number, dist: number, alt: number): V3 {
  return [alvo[0] + Math.sin(ang) * dist, alvo[1] + alt, alvo[2] + Math.cos(ang) * dist];
}
export function tremida(f: number, amp: number, seed = 1): V3 {
  return [Math.sin(f * 0.23 + seed) * amp + Math.sin(f * 0.71 + seed * 2) * amp * 0.4, Math.cos(f * 0.19 + seed * 3) * amp * 0.7, 0];
}
export const add = (a: V3, b: V3): V3 => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];

// ---------- bússola ----------
export function visor(s: number, trava: number, valor: string, antes?: string) {
  if (s < trava - 0.3) return { texto: antes ?? "", brilho: antes ? 0.8 : 0.12 };
  if (s < trava) {
    const n = valor.length;
    const k = Math.floor(s * 30);
    let x = "";
    for (let i = 0; i < n; i++) x += String((k * 7 + i * 13 + ((k * (i + 3)) % 7)) % 10);
    return { texto: x, brilho: 0.6 };
  }
  return { texto: valor, brilho: 0.85 + 0.15 * Math.sin((s - trava) * 15) * Math.exp(-(s - trava) * 2) };
}
export const agulhaTreme = (s: number, base = 0) => base + Math.sin(s * 9) * 0.07 + Math.sin(s * 23) * 0.03;

const qTmp = new THREE.Quaternion();
// bússola segurada na mão, virada para a câmera
export const InsertBussola: React.FC<{ A: V3; cam: V3; texto: string; brilho: number; agulha: number; luz?: number; mao?: boolean; manga?: string }> = ({ A, cam, texto, brilho, agulha, luz = 0, mao = true, manga = "#a9482a" }) => {
  const m = new THREE.Matrix4().lookAt(new THREE.Vector3(...cam), new THREE.Vector3(...A), new THREE.Vector3(0, 1, 0));
  qTmp.setFromRotationMatrix(m);
  const e = new THREE.Euler().setFromQuaternion(qTmp);
  return (
    <group position={A} rotation={e}>
      <group rotation={[0.25, 0, 0]}>
        <Bussola texto={texto} brilho={brilho} agulha={agulha} />
        {mao && (
          <group>
            {/* palma e dedos segurando por trás */}
            <mesh position={[0, -0.05, -0.07]} rotation={[0.1, 0, 0]}>
              <boxGeometry args={[0.3, 0.26, 0.07]} />
              <meshStandardMaterial color="#e9b98e" roughness={0.6} />
            </mesh>
            <mesh position={[0.17, -0.02, -0.01]} rotation={[0, 0, -0.2]}>
              <boxGeometry args={[0.07, 0.2, 0.08]} />
              <meshStandardMaterial color="#e9b98e" roughness={0.6} />
            </mesh>
            <mesh position={[0, -0.3, -0.18]} rotation={[0.6, 0, 0]}>
              <boxGeometry args={[0.3, 0.42, 0.3]} />
              <meshStandardMaterial color={manga} roughness={0.85} />
            </mesh>
          </group>
        )}
      </group>
      {luz > 0 && <pointLight position={[0, 0.25, 0.8]} color="#5ff5ff" intensity={luz * 0.3} distance={3} decay={2} />}
    </group>
  );
};
// bússola de pé na mão de um boneco (dentro do grupo da mão, unidades de stud)
export const BussolaNaMao: React.FC<{ texto?: string; brilho?: number; agulha?: number; luz?: number }> = ({ texto = "", brilho = 0.2, agulha = 0, luz = 0 }) => (
  <group position={[0, -0.25, 0.55]} rotation={[-1.2, 0, 0]} scale={1 / ESCALA}>
    <group scale={0.62}>
      <Bussola texto={texto} brilho={brilho} agulha={agulha} />
    </group>
    {luz > 0 && <pointLight position={[0, 0.15, 0.1]} color="#5ff5ff" intensity={luz} distance={4} decay={2} />}
  </group>
);

export type Grade = { sat?: number; contraste?: number; brilho?: number; vinheta?: number; bloom?: number; preto?: number };
export const INSERT_G: Grade = { bloom: 0.35, contraste: 0.04 };
export const LEMBRANCA: Grade = { sat: -0.38, contraste: -0.06, brilho: 0.05, vinheta: 0.7, bloom: 1.7 };

export type Plano = {
  t0: number; // início (s)
  nome: string;
  cena: (f: number, d: number) => React.ReactNode; // f = quadro local, d = duração (quadros)
  cam: (f: number, d: number) => CamF;
  grade?: Grade;
  mb?: number; // máximo de sub-quadros de borrão
};

export const lerp3 = mix3;
export const easeInOut = (t: number) => smoother(0, 1, t);
export const v3 = (x: number, y: number, z: number): V3 => [x, y, z];
export const dist = (a: V3, b: V3) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
export const along = (a: V3, b: V3, d: number): V3 => {
  const L = dist(a, b) || 1;
  return [a[0] + ((b[0] - a[0]) * d) / L, a[1] + ((b[1] - a[1]) * d) / L, a[2] + ((b[2] - a[2]) * d) / L];
};
export const clampT = clamp;
export const _uso = { lerp, smooth };
