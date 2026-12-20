// Boneco 3D em blocos (proporção R6: perna 1x2x1, tronco 2x2x1, cabeça cubo 1,25) com rosto 2D.
import * as THREE from "three";
import React, { useMemo } from "react";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { canvasTex, strawTex } from "./lib/tex";
import { faceTex, Expr } from "./lib/rosto";
import { rng } from "./lib/util";

export const ESCALA = 0.3; // 1 "stud" = 0,3 m  ->  boneco com ~1,6 m

export type Pose = {
  pernaE?: number; // rotação x (positivo = para trás)
  pernaD?: number;
  bracoE?: number; // rotação x (negativo = para frente)
  bracoD?: number;
  bracoEz?: number; // abre para o lado
  bracoDz?: number;
  tronco?: number; // inclinação (positivo = para frente)
  cabecaX?: number; // positivo = olha para baixo
  cabecaY?: number;
  cabecaZ?: number;
  pitch?: number; // giro do corpo inteiro (mergulho)
};

const geoCache = new Map<string, THREE.BufferGeometry>();
const rbox = (w: number, h: number, d: number, r = 0.08) => {
  const k = `${w},${h},${d},${r}`;
  if (!geoCache.has(k)) geoCache.set(k, new RoundedBoxGeometry(w, h, d, 3, r));
  return geoCache.get(k)!;
};

// ---------- roupas pintadas ----------
type Paint = (ctx: CanvasRenderingContext2D, w: number, h: number) => void;
const mat = (key: string, paint: Paint, rough = 0.85) =>
  new THREE.MeshStandardMaterial({ map: canvasTex(key, 256, 256, paint), roughness: rough });
const solid = (c: string, rough = 0.85) => new THREE.MeshStandardMaterial({ color: c, roughness: rough });

function noise(ctx: CanvasRenderingContext2D, w: number, h: number, seed: number, a = 0.06) {
  const r = rng(seed);
  for (let i = 0; i < 700; i++) {
    const v = r() > 0.5 ? 255 : 0;
    ctx.fillStyle = `rgba(${v},${v},${v},${a * r()})`;
    ctx.fillRect(r() * w, r() * h, 3, 3);
  }
}

export type Spec = {
  nome: string;
  pele: string;
  tronco: THREE.Material[]; // ordem: +x, -x, +y, -y, +z(frente), -z(costas)
  braco: THREE.Material[];
  perna: THREE.Material[];
  cabelo?: (pele: string) => React.ReactNode;
  acessorioTronco?: React.ReactNode;
};

const skin = "#e7b07a";

function tunicFront(base: string, dark: string, belt: string, neck = true): Paint {
  return (ctx, w, h) => {
    ctx.fillStyle = base;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, base.length * 13);
    if (neck) {
      ctx.fillStyle = skin;
      ctx.beginPath();
      ctx.moveTo(w * 0.4, 0);
      ctx.lineTo(w * 0.6, 0);
      ctx.lineTo(w * 0.5, h * 0.2);
      ctx.fill();
      ctx.strokeStyle = dark;
      ctx.lineWidth = 8;
      ctx.beginPath();
      ctx.moveTo(w * 0.36, 0);
      ctx.lineTo(w * 0.5, h * 0.24);
      ctx.lineTo(w * 0.64, 0);
      ctx.stroke();
    }
    ctx.strokeStyle = dark;
    ctx.lineWidth = 3;
    ctx.setLineDash([8, 6]);
    ctx.beginPath();
    ctx.moveTo(w * 0.5, h * 0.26);
    ctx.lineTo(w * 0.5, h * 0.8);
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = belt;
    ctx.fillRect(0, h * 0.8, w, h * 0.13);
    ctx.fillStyle = "#d8a945";
    ctx.fillRect(w * 0.44, h * 0.8, w * 0.12, h * 0.13);
    ctx.fillStyle = belt;
    ctx.fillRect(w * 0.47, h * 0.83, w * 0.06, h * 0.07);
    ctx.fillStyle = dark;
    ctx.fillRect(0, h * 0.93, w, h * 0.07);
  };
}
function tunicSide(base: string, dark: string, belt: string): Paint {
  return (ctx, w, h) => {
    ctx.fillStyle = base;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 99);
    ctx.fillStyle = belt;
    ctx.fillRect(0, h * 0.8, w, h * 0.13);
    ctx.fillStyle = dark;
    ctx.fillRect(0, h * 0.93, w, h * 0.07);
  };
}
function sleeve(base: string, dark: string, handFrac = 0.2): Paint {
  return (ctx, w, h) => {
    ctx.fillStyle = base;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 7);
    ctx.fillStyle = dark;
    ctx.fillRect(0, h * (1 - handFrac) - 22, w, 22);
    ctx.fillStyle = skin;
    ctx.fillRect(0, h * (1 - handFrac), w, h * handFrac);
  };
}
function pants(base: string, boot: string, bootFrac = 0.3): Paint {
  return (ctx, w, h) => {
    ctx.fillStyle = base;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 17);
    ctx.fillStyle = boot;
    ctx.fillRect(0, h * (1 - bootFrac), w, h * bootFrac);
    ctx.fillStyle = "rgba(255,255,255,0.12)";
    ctx.fillRect(0, h * (1 - bootFrac), w, 6);
  };
}

const six = (side: THREE.Material, top: THREE.Material, bottom: THREE.Material, front: THREE.Material, back: THREE.Material) => [
  side,
  side,
  top,
  bottom,
  front,
  back,
];

// ---------- cabelos ----------
function spikyHair(seed: number, color: string) {
  const r = rng(seed);
  const parts: THREE.BufferGeometry[] = [];
  const cap = new THREE.BoxGeometry(1.36, 0.42, 1.36);
  cap.translate(0, 0.56, -0.02);
  parts.push(cap);
  const back = new THREE.BoxGeometry(1.36, 0.9, 0.3);
  back.translate(0, 0.25, -0.56);
  parts.push(back);
  for (const sx of [-1, 1]) {
    const side = new THREE.BoxGeometry(0.22, 0.6, 1.1);
    side.translate(sx * 0.64, 0.38, -0.08);
    parts.push(side);
  }
  const add = (pos: THREE.Vector3, dir: THREE.Vector3, len: number, rad: number) => {
    const g = new THREE.ConeGeometry(rad, len, 4, 1);
    g.translate(0, len / 2, 0);
    const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir.clone().normalize());
    g.applyQuaternion(q);
    g.translate(pos.x, pos.y, pos.z);
    parts.push(g);
  };
  // topo e trás: espetos saindo para fora
  for (let i = 0; i < 26; i++) {
    const a = r() * Math.PI * 2;
    const rr = 0.2 + r() * 0.45;
    const p = new THREE.Vector3(Math.cos(a) * rr, 0.62 + r() * 0.1, Math.sin(a) * rr - 0.08);
    const d = new THREE.Vector3(p.x * 1.3, 0.9 + r() * 0.4, p.z * 1.3 - 0.35).normalize();
    add(p, d, 0.45 + r() * 0.35, 0.16 + r() * 0.08);
  }
  // franja caindo na testa
  for (let i = 0; i < 6; i++) {
    const x = -0.5 + i * 0.2 + (r() - 0.5) * 0.06;
    add(new THREE.Vector3(x, 0.66, 0.5), new THREE.Vector3((r() - 0.5) * 0.5, -0.55, 0.75), 0.42 + r() * 0.16, 0.13);
  }
  // laterais
  for (const sx of [-1, 1])
    for (let i = 0; i < 4; i++)
      add(new THREE.Vector3(sx * 0.66, 0.5 - i * 0.12, 0.2 - i * 0.22), new THREE.Vector3(sx * 0.7, -0.3 - r() * 0.3, -0.2), 0.35 + r() * 0.15, 0.13);
  const g = mergeGeometries(parts.map((p) => (p.index ? p.toNonIndexed() : p)));
  g.computeVertexNormals();
  return <mesh geometry={g} castShadow material={new THREE.MeshStandardMaterial({ color, roughness: 0.7, flatShading: true })} />;
}

function bunHair(color: string) {
  const m = new THREE.MeshStandardMaterial({ color, roughness: 0.75, flatShading: true });
  return (
    <group>
      <mesh position={[0, 0.58, -0.03]} geometry={rbox(1.36, 0.36, 1.36, 0.1)} material={m} castShadow />
      <mesh position={[0, 0.2, -0.6]} geometry={rbox(1.36, 0.95, 0.24, 0.08)} material={m} castShadow />
      {[-1, 1].map((s) => (
        <mesh key={s} position={[s * 0.66, 0.3, -0.1]} geometry={rbox(0.16, 0.7, 1.05, 0.06)} material={m} castShadow />
      ))}
      <mesh position={[0, 0.95, -0.35]} geometry={rbox(0.55, 0.45, 0.55, 0.15)} material={m} castShadow />
    </group>
  );
}

function hood(cloth: string) {
  const m = new THREE.MeshStandardMaterial({ color: cloth, roughness: 0.9 });
  return (
    <group>
      <mesh position={[0, 0.66, -0.04]} geometry={rbox(1.5, 0.24, 1.48, 0.1)} material={m} castShadow />
      <mesh position={[0, 0.0, -0.7]} geometry={rbox(1.5, 1.5, 0.2, 0.08)} material={m} castShadow />
      {[-1, 1].map((s) => (
        <mesh key={s} position={[s * 0.71, 0.05, -0.08]} geometry={rbox(0.14, 1.36, 1.38, 0.06)} material={m} castShadow />
      ))}
      <mesh position={[0, 0.9, -0.3]} rotation={[-0.5, 0, 0]} geometry={rbox(0.9, 0.4, 0.9, 0.1)} material={m} castShadow />
    </group>
  );
}

function beard3d(color: string) {
  const m = new THREE.MeshStandardMaterial({ color, roughness: 0.95, flatShading: true });
  const parts: THREE.BufferGeometry[] = [];
  const r = rng(3);
  const block = new THREE.BoxGeometry(1.18, 0.34, 0.3);
  block.translate(0, -0.62, 0.5);
  parts.push(block);
  for (let i = 0; i < 7; i++) {
    const g = new THREE.ConeGeometry(0.14, 0.45 + r() * 0.3, 4);
    g.rotateX(Math.PI);
    g.translate(-0.48 + i * 0.16, -0.95, 0.52 + (r() - 0.5) * 0.06);
    parts.push(g);
  }
  const g = mergeGeometries(parts.map((p) => (p.index ? p.toNonIndexed() : p)));
  g.computeVertexNormals();
  return <mesh geometry={g} material={m} castShadow />;
}

function strawHat() {
  const m = new THREE.MeshStandardMaterial({ map: strawTex(), roughness: 0.9 });
  const band = new THREE.MeshStandardMaterial({ color: "#7a3b2a", roughness: 0.8 });
  return (
    <group position={[0, 0.72, 0]} rotation={[0.08, 0, -0.06]}>
      <mesh material={m} castShadow>
        <cylinderGeometry args={[1.45, 1.55, 0.08, 24]} />
      </mesh>
      <mesh position={[0, 0.3, 0]} material={m} castShadow>
        <cylinderGeometry args={[0.62, 0.72, 0.55, 20]} />
      </mesh>
      <mesh position={[0, 0.1, 0]} material={band}>
        <cylinderGeometry args={[0.73, 0.73, 0.14, 20]} />
      </mesh>
    </group>
  );
}

// ---------- elenco ----------
let _cast: Record<string, Spec> | null = null;
export function elenco(): Record<string, Spec> {
  if (_cast) return _cast;
  const teoBase = "#b9653a",
    teoDark = "#7a3415",
    belt = "#4e3220";
  const teoT = {
    f: mat("teo-tf", tunicFront(teoBase, teoDark, belt)),
    s: mat("teo-ts", tunicSide(teoBase, teoDark, belt)),
  };
  const teo: Spec = {
    nome: "Teo",
    pele: skin,
    tronco: six(teoT.s, solid(teoBase), solid(teoDark), teoT.f, teoT.s),
    braco: six(mat("teo-arm", sleeve(teoBase, teoDark)), solid(teoBase), solid(skin), mat("teo-arm", sleeve(teoBase, teoDark)), mat("teo-arm", sleeve(teoBase, teoDark))),
    perna: six(mat("teo-leg", pants("#5b4632", "#33241a")), solid("#5b4632"), solid("#2a1d14"), mat("teo-leg", pants("#5b4632", "#33241a")), mat("teo-leg", pants("#5b4632", "#33241a"))),
    cabelo: () => spikyHair(12, "#5e3119"),
  };

  const cloak = "#4a4e5a",
    robe = "#7d8190";
  const guardF = mat("gd-tf", (ctx, w, h) => {
    ctx.fillStyle = cloak;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 5, 0.08);
    ctx.fillStyle = robe;
    ctx.fillRect(w * 0.3, 0, w * 0.4, h);
    ctx.fillStyle = "#3b3326";
    ctx.fillRect(w * 0.3, h * 0.72, w * 0.4, h * 0.07);
    ctx.strokeStyle = "#2d303a";
    ctx.lineWidth = 6;
    ctx.strokeRect(w * 0.3, -4, w * 0.4, h + 8);
  });
  const guardS = mat("gd-ts", (ctx, w, h) => {
    ctx.fillStyle = cloak;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 6, 0.08);
  });
  const guardArm = mat("gd-arm", sleeve(cloak, "#353843", 0.16));
  const guardLeg = mat("gd-leg", pants(robe, "#2c241c", 0.2));
  const guardiao: Spec = {
    nome: "Guardiao",
    pele: "#dca274",
    tronco: six(guardS, solid(cloak), solid(cloak), guardF, guardS),
    braco: six(guardArm, solid(cloak), solid("#dca274"), guardArm, guardArm),
    perna: six(guardLeg, solid(robe), solid("#2c241c"), guardLeg, guardLeg),
    cabelo: () => (
      <group>
        {hood(cloak)}
        {beard3d("#eceae6")}
      </group>
    ),
    acessorioTronco: (
      <group position={[0, 1.15, 0.53]}>
        <mesh>
          <torusGeometry args={[0.18, 0.05, 8, 20]} />
          <meshStandardMaterial color="#6f6a63" metalness={0.8} roughness={0.35} />
        </mesh>
        <mesh position={[0, -0.42, 0]}>
          <boxGeometry args={[0.08, 0.55, 0.06]} />
          <meshStandardMaterial color="#6f6a63" metalness={0.8} roughness={0.35} />
        </mesh>
        <mesh position={[0.08, -0.62, 0]}>
          <boxGeometry args={[0.16, 0.08, 0.06]} />
          <meshStandardMaterial color="#6f6a63" metalness={0.8} roughness={0.35} />
        </mesh>
        <mesh position={[0, 0.5, -0.02]}>
          <boxGeometry args={[0.03, 0.8, 0.02]} />
          <meshStandardMaterial color="#2a2522" />
        </mesh>
      </group>
    ),
  };

  const dress = "#5d7ea3",
    apron = "#efe4cc";
  const maeF = mat("mae-tf", (ctx, w, h) => {
    ctx.fillStyle = dress;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 8);
    ctx.fillStyle = apron;
    ctx.fillRect(w * 0.22, h * 0.32, w * 0.56, h * 0.68);
    ctx.fillStyle = skin;
    ctx.beginPath();
    ctx.moveTo(w * 0.38, 0);
    ctx.lineTo(w * 0.62, 0);
    ctx.lineTo(w * 0.5, h * 0.16);
    ctx.fill();
  });
  const maeS = mat("mae-ts", tunicSide(dress, "#3f5a7a", dress));
  const maeArm = mat("mae-arm", sleeve(dress, "#3f5a7a"));
  const maeLeg = mat("mae-leg", (ctx, w, h) => {
    ctx.fillStyle = dress;
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = "#3a2a1e";
    ctx.fillRect(0, h * 0.85, w, h * 0.15);
  });
  const mae: Spec = {
    nome: "Mae",
    pele: skin,
    tronco: six(maeS, solid(dress), solid(dress), maeF, maeS),
    braco: six(maeArm, solid(dress), solid(skin), maeArm, maeArm),
    perna: six(maeLeg, solid(dress), solid("#3a2a1e"), maeLeg, maeLeg),
    cabelo: () => bunHair("#4a2a16"),
  };

  const shirt = "#93ad4f";
  const tiaoF = mat("tiao-tf", (ctx, w, h) => {
    ctx.fillStyle = shirt;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 4);
    ctx.fillStyle = "#6b4426";
    ctx.fillRect(w * 0.2, 0, w * 0.1, h);
    ctx.fillRect(w * 0.7, 0, w * 0.1, h);
    ctx.fillStyle = "#56708e";
    ctx.fillRect(0, h * 0.82, w, h * 0.18);
  });
  const tiaoS = mat("tiao-ts", tunicSide(shirt, "#6c8838", "#56708e"));
  const tiaoArm = mat("tiao-arm", sleeve(shirt, "#6c8838", 0.45));
  const tiaoLeg = mat("tiao-leg", pants("#56708e", "#3b2a1e", 0.25));
  const tiao: Spec = {
    nome: "Tiao",
    pele: "#d99a68",
    tronco: six(tiaoS, solid(shirt), solid(shirt), tiaoF, tiaoS),
    braco: six(tiaoArm, solid(shirt), solid("#d99a68"), tiaoArm, tiaoArm),
    perna: six(tiaoLeg, solid("#56708e"), solid("#3b2a1e"), tiaoLeg, tiaoLeg),
    cabelo: () => strawHat(),
  };
  _cast = { teo, guardiao, mae, tiao };
  return _cast;
}

// ---------- componente ----------
export const Boneco: React.FC<{
  spec: Spec;
  expr: Expr;
  pose?: Pose;
  position?: [number, number, number];
  rotY?: number;
  handRef?: React.RefObject<THREE.Group | null>;
  headRef?: React.RefObject<THREE.Group | null>;
  largura?: number; // tronco mais largo (Tião)
}> = ({ spec, expr, pose = {}, position = [0, 0, 0], rotY = 0, handRef, headRef, largura = 1 }) => {
  const skinMat = useMemo(() => new THREE.MeshStandardMaterial({ color: spec.pele, roughness: 0.6 }), [spec.pele]);
  const faceMat = useMemo(
    () => new THREE.MeshStandardMaterial({ transparent: true, roughness: 0.6, polygonOffset: true, polygonOffsetFactor: -2 }),
    []
  );
  faceMat.map = faceTex(expr);
  faceMat.needsUpdate = true;
  const p = pose;
  const pivotY = 2.6;
  return (
    <group position={position} rotation={[0, rotY, 0]}>
      <group scale={ESCALA}>
        <group position={[0, pivotY, 0]} rotation={[p.pitch ?? 0, 0, 0]}>
          <group position={[0, -pivotY, 0]}>
            {/* pernas */}
            {[-1, 1].map((s) => (
              <group key={s} position={[s * 0.5 * largura, 2, 0]} rotation={[s < 0 ? p.pernaE ?? 0 : p.pernaD ?? 0, 0, 0]}>
                <mesh position={[0, -1, 0]} geometry={rbox(0.98 * largura, 2, 1)} material={spec.perna} castShadow receiveShadow />
              </group>
            ))}
            {/* tronco */}
            <group position={[0, 2, 0]} rotation={[p.tronco ?? 0, 0, 0]}>
              <mesh position={[0, 1, 0]} geometry={rbox(2 * largura, 2, 1)} material={spec.tronco} castShadow receiveShadow />
              {spec.acessorioTronco}
              {/* braços: E = lado -x da imagem do boneco */}
              {[-1, 1].map((s) => (
                <group
                  key={s}
                  position={[s * (1 * largura + 0.5), 1.9, 0]}
                  rotation={[s < 0 ? p.bracoE ?? 0 : p.bracoD ?? 0, 0, (s < 0 ? -(p.bracoEz ?? 0) : p.bracoDz ?? 0) * 1]}
                >
                  <mesh position={[0, -0.9, 0]} geometry={rbox(0.98, 2, 0.98)} material={spec.braco} castShadow receiveShadow />
                  {s > 0 && <group ref={handRef} position={[0, -1.95, 0]} />}
                </group>
              ))}
              {/* cabeça */}
              <group position={[0, 2.0, 0]} rotation={[p.cabecaX ?? 0, p.cabecaY ?? 0, p.cabecaZ ?? 0]} ref={headRef}>
                <mesh position={[0, 0.66, 0]} geometry={rbox(1.25, 1.2, 1.25, 0.14)} material={skinMat} castShadow receiveShadow />
                <mesh position={[0, 0.66, 0.628]} material={faceMat}>
                  <planeGeometry args={[1.16, 1.12]} />
                </mesh>
                <group position={[0, 0.66, 0]}>{spec.cabelo?.(spec.pele)}</group>
              </group>
            </group>
          </group>
        </group>
      </group>
    </group>
  );
};
