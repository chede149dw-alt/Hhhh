// Sombras vivas: silhuetas chapadas dos bonecos, passarinho de sombra, desenho na parede,
// a sombra de muitas cabeças do Acendedor, potes com sombras presas e o bando voando.
import * as THREE from "three";
import React, { useLayoutEffect, useMemo, useRef } from "react";
import { Boneco2, silMat, Pose, ESCALA } from "./boneco";
import { elenco2 } from "./elenco";
import { silhuetaTex } from "./tex2";
import { rng, V3, clamp, smooth } from "../bussola/lib/util";

const EX = { olhos: "normal", boca: "reta", sob: "normal" } as const;
export const ESC_K = (k: string) => (k === "juca" ? 0.8 : k === "acendedor" ? 1.14 : 1);
export const LARG_K = (k: string) => (k === "acendedor" ? 0.84 : 1);

// Silhueta numa parede. p = ponto da parede onde ficam os pés; rotY = orientação da parede (normal = +z local).
// alonga = esticar na vertical (luz baixa); inclina = cisalhamento lateral.
export const SombraParede: React.FC<{ k: string; p: V3; rotY?: number; pose?: Pose; escala?: number; alonga?: number; op?: number; vira?: number; extra?: React.ReactNode; naMao?: React.ReactNode }> = ({ k, p, rotY = 0, pose, escala = 1, alonga = 1, op = 1, vira = 0, extra, naMao }) => (
  <group position={p} rotation={[0, rotY, 0]}>
    <group scale={[escala, escala * alonga, 0.012]}>
      <Boneco2 spec={elenco2()[k]} expr={EX} pose={pose} rotY={vira} escala={ESC_K(k)} largura={LARG_K(k)} silhueta={silMat(op)} naMao={naMao} />
      {extra}
    </group>
  </group>
);

// Silhueta deitada no chão, saindo dos pés na direção `ang` (rad, em torno de y), comprimento relativo `comp`.
export const SombraChao: React.FC<{ k: string; p: V3; ang?: number; comp?: number; pose?: Pose; op?: number; escala?: number }> = ({ k, p, ang = 0, comp = 1, pose, op = 0.75, escala = 1 }) => (
  <group position={[p[0], p[1] + 0.012, p[2]]} rotation={[0, ang, 0]}>
    <group rotation={[-Math.PI / 2, 0, 0]} scale={[escala, escala * comp, 0.01]}>
      <Boneco2 spec={elenco2()[k]} expr={EX} pose={pose} escala={ESC_K(k)} largura={LARG_K(k)} silhueta={silMat(op)} />
    </group>
  </group>
);

// cabeças extras da sombra do Acendedor (coordenadas do boneco em studs; cabeça em y≈4.66)
export const CabecasExtras: React.FC<{ t: number; n?: number }> = ({ t, n = 4 }) => {
  const r = useMemo(() => rng(55), []);
  const off = useMemo(() => Array.from({ length: 6 }, () => [r() * 6, r() * 6, r() * 6]), [r]);
  return (
    <group scale={ESCALA * 1.14}>
      {Array.from({ length: n }, (_, i) => {
        const s = i % 2 ? 1 : -1;
        const x = s * (0.9 + Math.floor(i / 2) * 0.7) + Math.sin(t * 1.7 + off[i][0]) * 0.18;
        const y = 4.4 + Math.floor(i / 2) * 0.55 + Math.sin(t * 2.3 + off[i][1]) * 0.15;
        return (
          <group key={i} position={[x, y, 0]} rotation={[0, 0, s * 0.3 + Math.sin(t * 1.3 + off[i][2]) * 0.2]}>
            <mesh material={silMat(1)}>
              <boxGeometry args={[1.1, 1.05, 0.4]} />
            </mesh>
            {/* cabelinho/topo diferente para cada cabeça */}
            <mesh position={[0, 0.62, 0]} material={silMat(1)}>
              <boxGeometry args={[i % 3 === 0 ? 1.3 : 0.8, 0.3, 0.4]} />
            </mesh>
          </group>
        );
      })}
    </group>
  );
};

// ---------- passarinho de sombra ----------
function asaShape() {
  const s = new THREE.Shape();
  s.moveTo(0, 0);
  s.bezierCurveTo(0.25, 0.05, 0.6, 0.25, 0.95, 0.5);
  s.bezierCurveTo(0.7, 0.18, 0.55, 0.05, 0.6, -0.04);
  s.bezierCurveTo(0.4, -0.08, 0.15, -0.1, 0, -0.08);
  return new THREE.ShapeGeometry(s, 12);
}
function corpoShape() {
  const s = new THREE.Shape();
  s.moveTo(-0.55, 0.02);
  s.bezierCurveTo(-0.45, 0.16, -0.1, 0.18, 0.2, 0.12);
  s.bezierCurveTo(0.32, 0.22, 0.48, 0.2, 0.52, 0.1); // cabeça
  s.lineTo(0.68, 0.06); // bico
  s.lineTo(0.5, 0.02);
  s.bezierCurveTo(0.3, -0.12, -0.2, -0.12, -0.5, -0.04);
  s.lineTo(-0.85, -0.12); // rabo
  s.lineTo(-0.8, 0.06);
  s.closePath();
  return new THREE.ShapeGeometry(s, 12);
}
const GEO_ASA = asaShape();
const GEO_CORPO = corpoShape();
// passarinho chapado (plano xy), tamanho ~1 m de envergadura × escala
export const Passarinho: React.FC<{ t: number; p: V3; escala?: number; rotY?: number; op?: number; rotZ?: number }> = ({ t, p, escala = 1, rotY = 0, op = 1, rotZ = 0 }) => {
  const bat = Math.sin(t * 9);
  return (
    <group position={p} rotation={[0, rotY, rotZ]} scale={escala}>
      <mesh geometry={GEO_CORPO} material={silMat(op)} />
      <group position={[0.05, 0.08, 0]} scale={[1, 0.3 + 0.9 * bat, 1]}>
        <mesh geometry={GEO_ASA} material={silMat(op)} rotation={[0, 0, 0.6]} />
      </group>
      <group position={[0.0, 0.06, 0]} scale={[1, -(0.2 + 0.7 * bat), 1]}>
        <mesh geometry={GEO_ASA} material={silMat(op * 0.9)} rotation={[0, 0, 0.5]} />
      </group>
    </group>
  );
};

// ---------- desenho da casa feito pela sombra ----------
// plano xy (parede), largura ~2,4 m; u = progresso 0..1; fam = 0..1 aparecimento da família
const linha = (a: [number, number], b: [number, number], k: number, esp = 0.07) => {
  const dx = b[0] - a[0],
    dy = b[1] - a[1];
  const L = Math.hypot(dx, dy) * k;
  const ang = Math.atan2(dy, dx);
  return { x: a[0] + (Math.cos(ang) * L) / 2, y: a[1] + (Math.sin(ang) * L) / 2, L, ang, esp };
};
const TRACOS: [[number, number], [number, number]][] = [
  [[-1.1, 0], [1.1, 0]],
  [[1.1, 0], [1.1, 1.3]],
  [[1.1, 1.3], [0, 2.2]],
  [[0, 2.2], [-1.1, 1.3]],
  [[-1.1, 1.3], [-1.1, 0]],
  [[0.55, 1.75], [0.55, 2.3]],
  [[0.55, 2.3], [0.8, 2.3]],
  [[0.8, 2.3], [0.8, 1.55]],
];
export const DesenhoCasa: React.FC<{ p: V3; rotY?: number; u: number; fam: number; escala?: number; destaque?: number }> = ({ p, rotY = 0, u, fam, escala = 1, destaque = 0 }) => {
  const n = TRACOS.length;
  const figs = [
    { k: "pai", x: -0.6, s: 0.27 },
    { k: "mae", x: -0.2, s: 0.26 },
    { k: "nara", x: 0.2, s: 0.22 },
    { k: "juca", x: 0.55, s: 0.2 },
  ];
  return (
    <group position={p} rotation={[0, rotY, 0]} scale={escala}>
      {TRACOS.map(([a, b], i) => {
        const k = clamp(u * n - i);
        if (k <= 0) return null;
        const l = linha(a, b, k);
        return (
          <mesh key={i} position={[l.x, l.y, 0]} rotation={[0, 0, l.ang]} material={silMat(1)}>
            <planeGeometry args={[l.L + l.esp, l.esp]} />
          </mesh>
        );
      })}
      {figs.map((f, i) => {
        const a = clamp(fam * 4.4 - i * 1.0);
        if (a <= 0) return null;
        const pulse = i === 3 ? 1 + destaque * 0.12 * Math.max(0, Math.sin(destaque * 12)) : 1;
        return (
          <group key={f.k} position={[f.x, 0.04, 0]} scale={[f.s * pulse, f.s * a * pulse, 0.01]}>
            <Boneco2 spec={elenco2()[f.k]} expr={EX} escala={ESC_K(f.k) / 0.8} largura={LARG_K(f.k)} silhueta={silMat(1)} pose={i === 3 ? { bracoE: -0.5, bracoEz: 0.4 } : i === 2 ? { bracoD: -0.5, bracoDz: 0.4 } : {}} />
          </group>
        );
      })}
    </group>
  );
};

// ---------- potes de vidro com sombra presa ----------
const vidro = new THREE.MeshPhysicalMaterial({ color: "#d8eef2", transparent: true, opacity: 0.32, roughness: 0.05, metalness: 0, clearcoat: 1, depthWrite: false });
const tampa = new THREE.MeshStandardMaterial({ color: "#5a4632", roughness: 0.8 });
function lacreTex() {
  const c = document.createElement("canvas");
  c.width = c.height = 128;
  const x = c.getContext("2d")!;
  x.fillStyle = "#9b2222";
  x.beginPath();
  x.arc(64, 64, 62, 0, 7);
  x.fill();
  x.strokeStyle = "#e8c070";
  x.fillStyle = "#e8c070";
  x.lineWidth = 6;
  // lampião: alça, telhadinho, vidro, base
  x.beginPath();
  x.arc(64, 30, 9, Math.PI, 0);
  x.stroke();
  x.beginPath();
  x.moveTo(44, 44);
  x.lineTo(84, 44);
  x.lineTo(64, 32);
  x.closePath();
  x.fill();
  x.strokeRect(48, 46, 32, 34);
  x.fillRect(60, 54, 8, 16);
  x.fillRect(44, 82, 40, 8);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}
let _lacre: THREE.MeshStandardMaterial | null = null;
const lacreMat = () => (_lacre ??= new THREE.MeshStandardMaterial({ map: lacreTex(), roughness: 0.5 }));
const sombraNoPote = new THREE.MeshBasicMaterial({ color: "#050508", transparent: true, opacity: 0.92, side: THREE.DoubleSide, depthWrite: false });
// pote ~0,34 m de altura; t = tempo (s) para a sombrinha se debater
export const Pote: React.FC<{ t: number; seed?: number; selo?: boolean; aberto?: number; luz?: number }> = ({ t, seed = 1, selo = true, aberto = 0, luz = 0 }) => {
  const tex = useMemo(() => silhuetaTex(seed % 5), [seed]);
  const m = useMemo(() => {
    const mm = sombraNoPote.clone();
    mm.map = tex;
    mm.alphaTest = 0.4;
    return mm;
  }, [tex]);
  const bate = Math.sin(t * 7 + seed) * 0.5 + Math.sin(t * 13 + seed * 2) * 0.3;
  return (
    <group>
      <mesh position={[0, 0.17, 0]} material={vidro}>
        <cylinderGeometry args={[0.13, 0.12, 0.32, 16, 1, true]} />
      </mesh>
      <mesh position={[0, 0.005, 0]} material={vidro}>
        <cylinderGeometry args={[0.12, 0.12, 0.01, 16]} />
      </mesh>
      {aberto < 1 && (
        <group position={[aberto * 0.25, 0.34 + aberto * 0.15, 0]} rotation={[0, 0, -aberto * 1.2]}>
          <mesh material={tampa}>
            <cylinderGeometry args={[0.14, 0.14, 0.05, 16]} />
          </mesh>
          {selo && (
            <mesh position={[0, -0.075, 0.136]} material={lacreMat()}>
              <circleGeometry args={[0.065, 16]} />
            </mesh>
          )}
        </group>
      )}
      {aberto < 0.5 &&
        [0, Math.PI / 2].map((ry) => (
          <mesh key={ry} position={[bate * 0.02, 0.17 + Math.abs(bate) * 0.01, 0]} rotation={[0, ry, bate * 0.15]} material={m}>
            <planeGeometry args={[0.15, 0.28]} />
          </mesh>
        ))}
      {luz > 0 && <pointLight position={[0, 0.2, 0.2]} color="#bfe6ff" intensity={luz} distance={2.5} decay={2} />}
    </group>
  );
};

// ---------- bando de sombras voando (sprites) ----------
export type Voo = { de: V3; para: V3; t0: number; dur: number; seed: number; tam: number };
export function gerarBando(n: number, seed: number, de: (r: () => number) => V3, para: (r: () => number, i: number) => V3, t0: number, espalha: number, dur: [number, number], tam: [number, number]): Voo[] {
  const r = rng(seed);
  return Array.from({ length: n }, (_, i) => ({ de: de(r), para: para(r, i), t0: t0 + r() * espalha, dur: dur[0] + r() * (dur[1] - dur[0]), seed: i, tam: tam[0] + r() * (tam[1] - tam[0]) }));
}
export const Bando: React.FC<{ voos: Voo[]; t: number; cam: V3; op?: number }> = ({ voos, t, cam, op = 0.92 }) => {
  const mats = useMemo(
    () =>
      [0, 1, 2, 3, 4].map((k) => {
        const m = new THREE.MeshBasicMaterial({ map: silhuetaTex(k), transparent: true, alphaTest: 0.35, color: "#06060a", side: THREE.DoubleSide, depthWrite: false, fog: false });
        return m;
      }),
    []
  );
  mats.forEach((m) => (m.opacity = op));
  const ref = useRef<THREE.Group>(null);
  useLayoutEffect(() => {
    const g = ref.current;
    if (!g) return;
    g.children.forEach((c) => c.lookAt(cam[0], cam[1], cam[2]));
  });
  return (
    <group ref={ref}>
      {voos.map((v, i) => {
        const u = clamp((t - v.t0) / v.dur);
        if (u <= 0 || u >= 1) return <group key={i} visible={false} />;
        const e = smooth(0, 1, u);
        const x = v.de[0] + (v.para[0] - v.de[0]) * e;
        const z = v.de[2] + (v.para[2] - v.de[2]) * e;
        const arco = Math.sin(Math.PI * u) * 12;
        const y = v.de[1] + (v.para[1] - v.de[1]) * e + arco + Math.sin(t * 3 + v.seed) * 0.6;
        const s = v.tam * (1 + 0.15 * Math.sin(t * 8 + v.seed));
        return (
          <mesh key={i} position={[x, y, z]} material={mats[v.seed % 5]} scale={[s * 0.5, s, 1]} rotation={[0, 0, Math.sin(t * 5 + v.seed) * 0.4]}>
            <planeGeometry args={[1, 1]} />
          </mesh>
        );
      })}
    </group>
  );
};

// fumacinha escura sendo sugada (sombra entrando na chama): sprites que encolhem até o alvo
export const Sugadas: React.FC<{ t: number; de: V3[]; alvo: V3; periodo?: number; cam: V3 }> = ({ t, de, alvo, periodo = 1.6, cam }) => {
  const mat = useMemo(() => new THREE.MeshBasicMaterial({ map: silhuetaTex(2), transparent: true, alphaTest: 0.3, color: "#050508", side: THREE.DoubleSide, depthWrite: false, fog: false }), []);
  const ref = useRef<THREE.Group>(null);
  useLayoutEffect(() => {
    ref.current?.children.forEach((c) => c.lookAt(cam[0], cam[1], cam[2]));
  });
  return (
    <group ref={ref}>
      {de.map((p, i) => {
        const u = ((t + i * (periodo / de.length)) % periodo) / periodo;
        const e = u * u;
        const x = p[0] + (alvo[0] - p[0]) * e,
          y = p[1] + (alvo[1] - p[1]) * e + Math.sin(u * Math.PI) * 0.6,
          z = p[2] + (alvo[2] - p[2]) * e;
        const s = 0.5 * (1 - e * 0.85);
        return (
          <mesh key={i} position={[x, y, z]} material={mat} scale={[s * 0.5, s, 1]} rotation={[0, 0, u * 6]}>
            <planeGeometry args={[1, 1]} />
          </mesh>
        );
      })}
    </group>
  );
};
