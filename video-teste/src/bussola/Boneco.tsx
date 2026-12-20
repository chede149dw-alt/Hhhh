// Boneco 3D em blocos (proporção R6: perna 1x2x1, tronco 2x2x1, cabeça cubo 1,25) com rosto 2D.
import * as THREE from "three";
import React, { useMemo } from "react";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { canvasTex, strawTex } from "./lib/tex";
import { faceTex, Expr } from "./lib/rosto";
import { rng } from "./lib/util";
import { cabeloEspetado, cabeloCoque, cabeloVelho, barba, matCabelo } from "./lib/cabelo";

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
export type Paint = (ctx: CanvasRenderingContext2D, w: number, h: number) => void;
export const mat = (key: string, paint: Paint, rough = 0.85) =>
  new THREE.MeshStandardMaterial({ map: canvasTex(key, 512, 512, paint), roughness: rough });

// ---------- detalhes de costura ----------
export function pesponto(ctx: CanvasRenderingContext2D, x0: number, y0: number, x1: number, y1: number, cor: string, lw = 3) {
  ctx.save();
  ctx.strokeStyle = cor;
  ctx.lineWidth = lw;
  ctx.setLineDash([lw * 3, lw * 2.2]);
  ctx.beginPath();
  ctx.moveTo(x0, y0);
  ctx.lineTo(x1, y1);
  ctx.stroke();
  ctx.restore();
}
// faixa bordada: base escura com losangos cruzados (como os punhos da referência, mas com motivo próprio)
export function faixaBordada(ctx: CanvasRenderingContext2D, y: number, w: number, hh: number, base: string, linha: string) {
  ctx.fillStyle = base;
  ctx.fillRect(0, y, w, hh);
  ctx.strokeStyle = linha;
  ctx.lineWidth = Math.max(2, hh * 0.08);
  const step = hh * 0.9;
  ctx.beginPath();
  for (let x = -step; x < w + step; x += step) {
    ctx.moveTo(x, y + hh * 0.2);
    ctx.lineTo(x + step / 2, y + hh * 0.8);
    ctx.lineTo(x + step, y + hh * 0.2);
  }
  ctx.stroke();
  ctx.fillStyle = linha;
  for (let x = step / 2; x < w; x += step) {
    ctx.beginPath();
    ctx.arc(x - step / 2 + step / 2, y + hh * 0.2, hh * 0.07, 0, 7);
    ctx.fill();
  }
  ctx.fillStyle = "rgba(0,0,0,0.25)";
  ctx.fillRect(0, y, w, hh * 0.1);
  ctx.fillRect(0, y + hh * 0.9, w, hh * 0.1);
}
function rebites(ctx: CanvasRenderingContext2D, y: number, w: number, n: number, r: number) {
  for (let i = 0; i < n; i++) {
    const x = ((i + 0.5) / n) * w;
    const g = ctx.createRadialGradient(x - r * 0.3, y - r * 0.3, 0, x, y, r);
    g.addColorStop(0, "#fff2c4");
    g.addColorStop(0.5, "#d8a945");
    g.addColorStop(1, "#6e4a18");
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.arc(x, y, r, 0, 7);
    ctx.fill();
  }
}
export const solid = (c: string, rough = 0.85) => new THREE.MeshStandardMaterial({ color: c, roughness: rough });

export function noise(ctx: CanvasRenderingContext2D, w: number, h: number, seed: number, a = 0.06) {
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

const skin = "#e9b98e";

export function tunicFront(base: string, dark: string, belt: string, neck = true): Paint {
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
export function tunicSide(base: string, dark: string, belt: string): Paint {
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
export function sleeve(base: string, dark: string, handFrac = 0.2, mao = skin): Paint {
  return (ctx, w, h) => {
    ctx.fillStyle = base;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 7);
    ctx.fillStyle = dark;
    ctx.fillRect(0, h * (1 - handFrac) - 22, w, 22);
    ctx.fillStyle = mao;
    ctx.fillRect(0, h * (1 - handFrac), w, h * handFrac);
  };
}
export function pants(base: string, boot: string, bootFrac = 0.3): Paint {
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

export const six = (side: THREE.Material, top: THREE.Material, bottom: THREE.Material, front: THREE.Material, back: THREE.Material) => [
  side,
  side,
  top,
  bottom,
  front,
  back,
];

// ---------- cabelos ----------
export function strawHat() {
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

function teoFrente(base: string, dark: string, belt: string, trim: string): Paint {
  return (ctx, w, h) => {
    tunicFront(base, dark, belt)(ctx, w, h);
    // dobra/sombra de tecido
    const g = ctx.createLinearGradient(0, 0, w, 0);
    g.addColorStop(0, "rgba(0,0,0,0.12)");
    g.addColorStop(0.5, "rgba(255,255,255,0.04)");
    g.addColorStop(1, "rgba(0,0,0,0.12)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h * 0.8);
    // botões da gola
    for (const yy of [0.32, 0.46, 0.6]) {
      ctx.fillStyle = "#3a2010";
      ctx.beginPath();
      ctx.arc(w * 0.5, h * yy, w * 0.018, 0, 7);
      ctx.fill();
    }
    // alça de couro na diagonal (ombro direito da imagem -> quadril esquerdo)
    ctx.save();
    ctx.translate(w * 0.5, h * 0.45);
    ctx.rotate(-0.78);
    ctx.fillStyle = "#5b3a22";
    ctx.fillRect(-w * 0.9, -h * 0.055, w * 1.8, h * 0.11);
    ctx.fillStyle = "rgba(255,255,255,0.08)";
    ctx.fillRect(-w * 0.9, -h * 0.055, w * 1.8, h * 0.02);
    pesponto(ctx, -w * 0.9, -h * 0.035, w * 0.9, -h * 0.035, "#c9a06a", 2);
    pesponto(ctx, -w * 0.9, h * 0.035, w * 0.9, h * 0.035, "#c9a06a", 2);
    // fivela
    ctx.fillStyle = "#d8a945";
    ctx.fillRect(w * 0.12, -h * 0.07, w * 0.08, h * 0.14);
    ctx.fillStyle = "#5b3a22";
    ctx.fillRect(w * 0.14, -h * 0.045, w * 0.04, h * 0.09);
    ctx.restore();
    // cinto com rebites
    rebites(ctx, h * 0.865, w, 9, w * 0.017);
    // barra bordada
    faixaBordada(ctx, h * 0.93, w, h * 0.07, dark, trim);
  };
}
function teoLado(base: string, dark: string, belt: string, trim: string): Paint {
  return (ctx, w, h) => {
    tunicSide(base, dark, belt)(ctx, w, h);
    rebites(ctx, h * 0.865, w, 4, w * 0.017);
    faixaBordada(ctx, h * 0.93, w, h * 0.07, dark, trim);
  };
}
function teoManga(base: string, dark: string, trim: string): Paint {
  return (ctx, w, h) => {
    ctx.fillStyle = base;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 7);
    faixaBordada(ctx, h * 0.62, w, h * 0.16, dark, trim);
    ctx.fillStyle = skin;
    ctx.fillRect(0, h * 0.8, w, h * 0.2);
    ctx.fillStyle = "rgba(0,0,0,0.12)";
    ctx.fillRect(0, h * 0.8, w, h * 0.015);
  };
}
function teoCalca(base: string, boot: string): Paint {
  return (ctx, w, h) => {
    pants(base, boot, 0.32)(ctx, w, h);
    // dobra da bota
    ctx.fillStyle = "#4a3222";
    ctx.fillRect(0, h * 0.68, w, h * 0.07);
    pesponto(ctx, 0, h * 0.715, w, h * 0.715, "#a37c55", 2);
    // remendo no joelho
    ctx.fillStyle = "rgba(0,0,0,0.12)";
    ctx.fillRect(w * 0.28, h * 0.36, w * 0.44, h * 0.16);
    ctx.strokeStyle = "#8a6a4a";
    ctx.lineWidth = 2;
    ctx.setLineDash([6, 4]);
    ctx.strokeRect(w * 0.28, h * 0.36, w * 0.44, h * 0.16);
    ctx.setLineDash([]);
  };
}

// ---------- elenco ----------
let _cast: Record<string, Spec> | null = null;
export function elenco(): Record<string, Spec> {
  if (_cast) return _cast;
  const teoBase = "#a9482a",
    teoDark = "#6c2414",
    belt = "#4e3220";
  const trim = "#e2b45a";
  const teoT = {
    f: mat("teo-tf", teoFrente(teoBase, teoDark, belt, trim)),
    s: mat("teo-ts", teoLado(teoBase, teoDark, belt, trim)),
  };
  const teoArm = mat("teo-arm", teoManga(teoBase, teoDark, trim));
  const teoLeg = mat("teo-leg", teoCalca("#5b4632", "#33241a"));
  const teo: Spec = {
    nome: "Teo",
    pele: skin,
    tronco: six(teoT.s, solid(teoBase), solid(teoDark), teoT.f, teoT.s),
    braco: six(teoArm, solid(teoBase), solid(skin), teoArm, teoArm),
    perna: six(teoLeg, solid("#5b4632"), solid("#2a1d14"), teoLeg, teoLeg),
    cabelo: ((g) => () => <mesh geometry={g} material={matCabelo()} castShadow receiveShadow />)(cabeloEspetado(12, { base: "#4a2414", ponta: "#94512c" })),
  };

  const cloak = "#4a4e5a",
    robe = "#7d8190";
  const guardF = mat("gd-tf", (ctx, w, h) => {
    ctx.fillStyle = cloak;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 5, 0.08);
    ctx.fillStyle = robe;
    ctx.fillRect(w * 0.3, 0, w * 0.4, h);
    noise(ctx, w, h, 15, 0.05);
    // pregas da túnica
    ctx.strokeStyle = "rgba(0,0,0,0.18)";
    ctx.lineWidth = 3;
    for (const x of [0.4, 0.5, 0.6]) {
      ctx.beginPath();
      ctx.moveTo(w * x, h * 0.78);
      ctx.lineTo(w * x, h);
      ctx.stroke();
    }
    // cinto de corda com nó
    ctx.fillStyle = "#8a7550";
    ctx.fillRect(w * 0.3, h * 0.72, w * 0.4, h * 0.06);
    ctx.strokeStyle = "#5e4e32";
    ctx.lineWidth = 3;
    for (let x = w * 0.3; x < w * 0.7; x += 12) {
      ctx.beginPath();
      ctx.moveTo(x, h * 0.72);
      ctx.lineTo(x + 8, h * 0.78);
      ctx.stroke();
    }
    ctx.fillStyle = "#8a7550";
    ctx.fillRect(w * 0.55, h * 0.78, w * 0.035, h * 0.16);
    // bordas da capa com debrum costurado
    ctx.fillStyle = "#2d303a";
    ctx.fillRect(w * 0.27, 0, w * 0.04, h);
    ctx.fillRect(w * 0.69, 0, w * 0.04, h);
    pesponto(ctx, w * 0.29, 0, w * 0.29, h, "#8d93a3", 2);
    pesponto(ctx, w * 0.71, 0, w * 0.71, h, "#8d93a3", 2);
    faixaBordada(ctx, h * 0.94, w, h * 0.06, "#2d303a", "#8d93a3");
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
    cabelo: ((h, b) => () => (
      <group>
        <mesh geometry={h} material={matCabelo()} castShadow receiveShadow />
        <mesh geometry={b} material={matCabelo()} castShadow receiveShadow />
      </group>
    ))(cabeloVelho(8, { base: "#b9b4ad", ponta: "#f4f1ea" }), barba(4, { base: "#cfcac2", ponta: "#f7f4ee" })),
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
    // alças, bolso e babado do avental
    ctx.fillRect(w * 0.24, 0, w * 0.06, h * 0.33);
    ctx.fillRect(w * 0.7, 0, w * 0.06, h * 0.33);
    ctx.strokeStyle = "#cbbd9f";
    ctx.lineWidth = 3;
    ctx.strokeRect(w * 0.36, h * 0.6, w * 0.28, h * 0.16);
    pesponto(ctx, w * 0.24, h * 0.34, w * 0.76, h * 0.34, "#b9a782", 2);
    ctx.fillStyle = "#f6eedc";
    for (let x = w * 0.22; x < w * 0.78; x += 16) {
      ctx.beginPath();
      ctx.arc(x + 8, h * 0.985, 8, Math.PI, 0);
      ctx.fill();
    }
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
    cabelo: ((g) => () => <mesh geometry={g} material={matCabelo()} castShadow receiveShadow />)(cabeloCoque(5, { base: "#4a2616", ponta: "#86512e" })),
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
  pele?: string; // troca a cor da pele (susto: "ficou branco")
  naMao?: React.ReactNode; // objeto na mão direita (unidades de stud, origem na ponta do braço)
  naMaoE?: React.ReactNode;
  escala?: number;
}> = ({ spec, expr, pose = {}, position = [0, 0, 0], rotY = 0, handRef, headRef, largura = 1, pele, naMao, naMaoE, escala = 1 }) => {
  const skinMat = useMemo(() => new THREE.MeshStandardMaterial({ color: spec.pele, roughness: 0.6 }), [spec.pele]);
  skinMat.color.set(pele ?? spec.pele);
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
      <group scale={ESCALA * escala}>
        <group position={[0, pivotY, 0]} rotation={[p.pitch ?? 0, 0, 0]}>
          <group position={[0, -pivotY, 0]}>
            {/* pernas */}
            {[-1, 1].map((s) => (
              <group key={s} position={[s * 0.5 * largura, 2, 0]} rotation={[s < 0 ? p.pernaE ?? 0 : p.pernaD ?? 0, 0, 0]}>
                <mesh position={[0, -1, 0]} geometry={rbox(0.98 * largura, 2, 1, 0.05)} material={spec.perna} castShadow receiveShadow />
              </group>
            ))}
            {/* tronco */}
            <group position={[0, 2, 0]} rotation={[p.tronco ?? 0, 0, 0]}>
              <mesh position={[0, 1, 0]} geometry={rbox(2 * largura, 2, 1, 0.05)} material={spec.tronco} castShadow receiveShadow />
              {spec.acessorioTronco}
              {/* braços: E = lado -x da imagem do boneco */}
              {[-1, 1].map((s) => (
                <group
                  key={s}
                  position={[s * (1 * largura + 0.5), 1.9, 0]}
                  rotation={[s < 0 ? p.bracoE ?? 0 : p.bracoD ?? 0, 0, (s < 0 ? -(p.bracoEz ?? 0) : p.bracoDz ?? 0) * 1]}
                >
                  <mesh position={[0, -0.9, 0]} geometry={rbox(0.98, 2, 0.98, 0.05)} material={spec.braco} castShadow receiveShadow />
                  {s > 0 && (
                    <group ref={handRef} position={[0, -1.95, 0]}>
                      {naMao}
                    </group>
                  )}
                  {s < 0 && naMaoE && <group position={[0, -1.95, 0]}>{naMaoE}</group>}
                </group>
              ))}
              {/* cabeça */}
              <group position={[0, 2.0, 0]} rotation={[p.cabecaX ?? 0, p.cabecaY ?? 0, p.cabecaZ ?? 0]} ref={headRef}>
                <mesh position={[0, 0.66, 0]} geometry={rbox(1.25, 1.2, 1.25, 0.11)} material={skinMat} castShadow receiveShadow />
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
