// Elenco do filme 3 "O Herói de Sete Segundos".
import * as THREE from "three";
import React, { useRef } from "react";
import { useFrame } from "@react-three/fiber";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { mat, solid, six, noise, pesponto, Paint, Spec } from "../bussola/Boneco";
import { matCabelo } from "../bussola/lib/cabelo";
import { Capacete } from "./objetos3";
import { MascaraPapelao } from "./casa";
import { cabeloDavi, cabeloBia, cabeloVentania, cabeloCachosCoque, cabeloCurtinho, cabeloSurfista, cabeloVovo } from "./cabelos";

const PELE_D = "#c98a5e";
const PELE_B = "#c98a5e";

function gola(ctx: CanvasRenderingContext2D, w: number, h: number, pele: string) {
  ctx.fillStyle = pele;
  ctx.beginPath();
  ctx.moveTo(w * 0.38, 0);
  ctx.lineTo(w * 0.62, 0);
  ctx.lineTo(w * 0.5, h * 0.14);
  ctx.fill();
}
// ---------- Davi: moletom azul com zíper e bolso canguru, bermuda cáqui, tênis ----------
const daviFrente: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#2f6fc4";
  ctx.fillRect(0, 0, w, h);
  noise(ctx, w, h, 301, 0.06);
  ctx.fillStyle = "#24589e";
  ctx.fillRect(0, 0, w, h * 0.12);
  gola(ctx, w, h, PELE_D);
  ctx.fillStyle = "#d8dde6";
  ctx.fillRect(w * 0.49, h * 0.1, w * 0.02, h * 0.8);
  ctx.fillStyle = "#e8ecf2";
  ctx.fillRect(w * 0.47, h * 0.18, w * 0.06, h * 0.05);
  // bolso canguru
  ctx.strokeStyle = "#24589e";
  ctx.lineWidth = 6;
  ctx.beginPath();
  ctx.moveTo(w * 0.22, h * 0.86);
  ctx.lineTo(w * 0.3, h * 0.6);
  ctx.lineTo(w * 0.7, h * 0.6);
  ctx.lineTo(w * 0.78, h * 0.86);
  ctx.stroke();
  // cordões
  ctx.fillStyle = "#ffffff";
  ctx.fillRect(w * 0.4, h * 0.12, w * 0.02, h * 0.22);
  ctx.fillRect(w * 0.58, h * 0.12, w * 0.02, h * 0.18);
  // raio pintado no peito (ele mesmo desenhou depois)
  ctx.fillStyle = "#ffd23a";
  ctx.beginPath();
  ctx.moveTo(w * 0.32, h * 0.22);
  ctx.lineTo(w * 0.42, h * 0.22);
  ctx.lineTo(w * 0.37, h * 0.33);
  ctx.lineTo(w * 0.44, h * 0.33);
  ctx.lineTo(w * 0.31, h * 0.5);
  ctx.lineTo(w * 0.35, h * 0.37);
  ctx.lineTo(w * 0.29, h * 0.37);
  ctx.closePath();
  ctx.fill();
  ctx.fillStyle = "#24589e";
  ctx.fillRect(0, h * 0.88, w, h * 0.12);
};
const daviLado: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#2f6fc4";
  ctx.fillRect(0, 0, w, h);
  noise(ctx, w, h, 302, 0.06);
  ctx.fillStyle = "#24589e";
  ctx.fillRect(0, h * 0.88, w, h * 0.12);
};
const daviManga: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#2f6fc4";
  ctx.fillRect(0, 0, w, h * 0.78);
  noise(ctx, w, h * 0.78, 303, 0.06);
  ctx.fillStyle = "#24589e";
  ctx.fillRect(0, h * 0.7, w, h * 0.08);
  ctx.fillStyle = PELE_D;
  ctx.fillRect(0, h * 0.78, w, h * 0.22);
};
const daviPerna: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#b9a27a";
  ctx.fillRect(0, 0, w, h * 0.45);
  noise(ctx, w, h * 0.45, 304, 0.06);
  pesponto(ctx, 0, h * 0.42, w, h * 0.42, "#8a7452", 2);
  ctx.fillStyle = PELE_D;
  ctx.fillRect(0, h * 0.45, w, h * 0.3);
  ctx.fillStyle = "#ffffff";
  ctx.fillRect(0, h * 0.7, w, h * 0.08);
  ctx.fillStyle = "#e8433a";
  ctx.fillRect(0, h * 0.78, w, h * 0.22);
  ctx.fillStyle = "#ffffff";
  ctx.fillRect(0, h * 0.94, w, h * 0.06);
};
// ---------- Bia: camiseta listrada lilás + macacão jeans ----------
const listras = (ctx: CanvasRenderingContext2D, w: number, h: number, hh: number) => {
  for (let y = 0, k = 0; y < hh; y += h * 0.08, k++) {
    ctx.fillStyle = k % 2 ? "#c9a4e8" : "#f3ecfa";
    ctx.fillRect(0, y, w, h * 0.08);
  }
};
const biaFrente: Paint = (ctx, w, h) => {
  listras(ctx, w, h, h);
  ctx.fillStyle = "#4a7fc0";
  ctx.fillRect(w * 0.22, h * 0.35, w * 0.56, h * 0.65);
  ctx.fillRect(w * 0.24, 0, w * 0.1, h * 0.38);
  ctx.fillRect(w * 0.66, 0, w * 0.1, h * 0.38);
  for (const x of [0.29, 0.71]) {
    ctx.fillStyle = "#ffd23a";
    ctx.beginPath();
    ctx.arc(w * x, h * 0.4, w * 0.03, 0, 7);
    ctx.fill();
  }
  // bolso com estrela
  ctx.fillStyle = "#3c6aa6";
  ctx.fillRect(w * 0.38, h * 0.52, w * 0.24, h * 0.18);
  ctx.fillStyle = "#ffd23a";
  ctx.beginPath();
  for (let i = 0; i < 10; i++) {
    const a = -Math.PI / 2 + (i * Math.PI) / 5;
    const rr = i % 2 ? w * 0.03 : w * 0.07;
    ctx.lineTo(w * 0.5 + Math.cos(a) * rr, h * 0.61 + Math.sin(a) * rr);
  }
  ctx.fill();
  pesponto(ctx, w * 0.22, h * 0.36, w * 0.22, h, "#ffd23a", 2);
  pesponto(ctx, w * 0.78, h * 0.36, w * 0.78, h, "#ffd23a", 2);
};
const biaLado: Paint = (ctx, w, h) => {
  listras(ctx, w, h, h);
  ctx.fillStyle = "#4a7fc0";
  ctx.fillRect(0, h * 0.35, w, h * 0.65);
};
const biaManga: Paint = (ctx, w, h) => {
  listras(ctx, w, h, h * 0.4);
  ctx.fillStyle = PELE_B;
  ctx.fillRect(0, h * 0.4, w, h * 0.6);
};
const biaPerna: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#4a7fc0";
  ctx.fillRect(0, 0, w, h * 0.62);
  noise(ctx, w, h * 0.62, 311, 0.06);
  ctx.fillStyle = "#3c6aa6";
  ctx.fillRect(0, h * 0.56, w, h * 0.06);
  ctx.fillStyle = PELE_B;
  ctx.fillRect(0, h * 0.62, w, h * 0.16);
  ctx.fillStyle = "#ff7fb0";
  ctx.fillRect(0, h * 0.78, w, h * 0.22);
};
// ---------- Ventania: macacão roxo com raios ciano ----------
const ventFrente: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#5b2a8a";
  ctx.fillRect(0, 0, w, h);
  noise(ctx, w, h, 321, 0.07);
  ctx.fillStyle = "#3a1760";
  ctx.fillRect(0, 0, w * 0.22, h);
  ctx.fillRect(w * 0.78, 0, w * 0.22, h);
  ctx.fillStyle = "#5ff0ff";
  ctx.beginPath();
  ctx.moveTo(w * 0.56, h * 0.08);
  ctx.lineTo(w * 0.36, h * 0.5);
  ctx.lineTo(w * 0.5, h * 0.5);
  ctx.lineTo(w * 0.42, h * 0.92);
  ctx.lineTo(w * 0.66, h * 0.42);
  ctx.lineTo(w * 0.52, h * 0.42);
  ctx.closePath();
  ctx.fill();
  ctx.fillStyle = "#1b0e2e";
  ctx.fillRect(0, h * 0.82, w, h * 0.1);
  ctx.fillStyle = "#5ff0ff";
  ctx.fillRect(w * 0.44, h * 0.83, w * 0.12, h * 0.08);
  gola(ctx, w, h, "#f0c8a8");
};
const ventLado: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#3a1760";
  ctx.fillRect(0, 0, w, h);
  ctx.fillStyle = "#5ff0ff";
  ctx.fillRect(w * 0.45, 0, w * 0.1, h);
  ctx.fillStyle = "#1b0e2e";
  ctx.fillRect(0, h * 0.82, w, h * 0.1);
};
const ventManga: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#5b2a8a";
  ctx.fillRect(0, 0, w, h);
  ctx.fillStyle = "#5ff0ff";
  ctx.fillRect(0, h * 0.3, w, h * 0.04);
  ctx.fillStyle = "#1b0e2e";
  ctx.fillRect(0, h * 0.72, w, h * 0.28); // luvas
};
const ventPerna: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#5b2a8a";
  ctx.fillRect(0, 0, w, h * 0.7);
  ctx.fillStyle = "#5ff0ff";
  ctx.fillRect(w * 0.45, 0, w * 0.1, h * 0.7);
  ctx.fillStyle = "#1b0e2e";
  ctx.fillRect(0, h * 0.7, w, h * 0.3); // botas
  ctx.fillStyle = "#5ff0ff";
  ctx.fillRect(0, h * 0.72, w, h * 0.03);
};
// ---------- figurantes da praia ----------
const regata =
  (cor: string, pele: string, txt?: string): Paint =>
  (ctx, w, h) => {
    ctx.fillStyle = cor;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, cor.length * 7, 0.05);
    ctx.fillStyle = pele;
    ctx.beginPath();
    ctx.moveTo(w * 0.3, 0);
    ctx.lineTo(w * 0.7, 0);
    ctx.lineTo(w * 0.5, h * 0.28);
    ctx.fill();
    if (txt) {
      ctx.fillStyle = "#ffffff";
      ctx.font = `bold ${w * 0.11}px sans-serif`;
      ctx.textAlign = "center";
      ctx.fillText(txt, w * 0.5, h * 0.6);
    }
  };
const mangaPele = (cor: string, pele: string, frac = 0.12): Paint => (ctx, w, h) => {
  ctx.fillStyle = cor;
  ctx.fillRect(0, 0, w, h * frac);
  ctx.fillStyle = pele;
  ctx.fillRect(0, h * frac, w, h * (1 - frac));
};
const shortsPerna = (cor: string, pele: string, pe = "#3a2a1e"): Paint => (ctx, w, h) => {
  ctx.fillStyle = cor;
  ctx.fillRect(0, 0, w, h * 0.4);
  noise(ctx, w, h * 0.4, cor.length * 3, 0.06);
  ctx.fillStyle = pele;
  ctx.fillRect(0, h * 0.4, w, h * 0.5);
  ctx.fillStyle = pe;
  ctx.fillRect(0, h * 0.9, w, h * 0.1);
};
const maioFlor: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#e05a8a";
  ctx.fillRect(0, 0, w, h);
  const cores = ["#ffd23a", "#ffffff", "#7fd0ff"];
  for (let i = 0; i < 26; i++) {
    ctx.fillStyle = cores[i % 3];
    const x = ((i * 97) % 100) / 100,
      y = ((i * 57) % 100) / 100;
    ctx.beginPath();
    ctx.arc(w * x, h * y, w * 0.035, 0, 7);
    ctx.fill();
  }
  ctx.fillStyle = "#a8693f";
  ctx.beginPath();
  ctx.moveTo(w * 0.3, 0);
  ctx.lineTo(w * 0.7, 0);
  ctx.lineTo(w * 0.5, h * 0.22);
  ctx.fill();
};
const enfermeira: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#5fa88a";
  ctx.fillRect(0, 0, w, h);
  noise(ctx, w, h, 331, 0.05);
  gola(ctx, w, h, "#8a5a3e");
  ctx.fillStyle = "#4a8a70";
  ctx.fillRect(w * 0.6, h * 0.3, w * 0.18, h * 0.16);
  ctx.fillStyle = "#ffffff";
  ctx.fillRect(w * 0.66, h * 0.32, w * 0.06, h * 0.1);
  ctx.fillRect(w * 0.63, h * 0.35, w * 0.12, h * 0.04);
};
const capaChuva: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#f2c12e";
  ctx.fillRect(0, 0, w, h);
  noise(ctx, w, h, 341, 0.06);
  ctx.fillStyle = "#d8a81e";
  for (const y of [0.3, 0.5, 0.7]) {
    ctx.beginPath();
    ctx.arc(w * 0.5, h * y, w * 0.025, 0, 7);
    ctx.fill();
  }
};

// ---------- acessórios ----------
const vermelho = new THREE.MeshStandardMaterial({ color: "#d8352b", roughness: 0.6 });
const branco = new THREE.MeshStandardMaterial({ color: "#f2f2ee", roughness: 0.6 });
const pretoOc = new THREE.MeshStandardMaterial({ color: "#16161c", roughness: 0.3, metalness: 0.4 });
// boné virado para trás (aba em -z)
const Bone: React.FC<{ cor?: THREE.Material; aba?: number }> = ({ cor = vermelho, aba = -1 }) => (
  <group position={[0, 0.5, -0.02]}>
    <mesh scale={[0.7, 0.42, 0.72]} position={[0, 0.06, 0]} material={cor} castShadow>
      <sphereGeometry args={[1, 20, 12, 0, Math.PI * 2, 0, Math.PI / 2]} />
    </mesh>
    <mesh position={[0, 0.06, aba * 0.86]} rotation={[aba * -0.12, 0, 0]} material={cor} castShadow>
      <boxGeometry args={[0.95, 0.05, 0.5]} />
    </mesh>
    <mesh position={[0, 0.49, 0]} material={branco}>
      <sphereGeometry args={[0.06, 8, 6]} />
    </mesh>
    {/* faixa de ajuste com o buraquinho na frente (já que está virado) */}
    <mesh position={[0, 0.1, 0.69]} material={branco}>
      <boxGeometry args={[0.36, 0.08, 0.03]} />
    </mesh>
  </group>
);
// mochila térmica de entregador (coordenadas do tronco)
const mochilaMat = () => {
  const c = document.createElement("canvas");
  c.width = c.height = 256;
  const x = c.getContext("2d")!;
  x.fillStyle = "#f2b417";
  x.fillRect(0, 0, 256, 256);
  x.fillStyle = "#d8352b";
  x.beginPath();
  x.moveTo(128, 70);
  x.lineTo(190, 180);
  x.lineTo(66, 180);
  x.closePath();
  x.fill();
  x.fillStyle = "#ffd96a";
  for (const [px, py] of [
    [120, 120],
    [145, 150],
    [105, 160],
  ]) {
    x.beginPath();
    x.arc(px, py, 9, 0, 7);
    x.fill();
  }
  x.fillStyle = "#ffffff";
  x.font = "bold 34px sans-serif";
  x.textAlign = "center";
  x.fillText("PIZZA", 128, 230);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
};
let _moch: THREE.MeshStandardMaterial[] | null = null;
const Mochila: React.FC = () => {
  if (!_moch) {
    const lado = new THREE.MeshStandardMaterial({ color: "#f2b417", roughness: 0.6 });
    const costas = new THREE.MeshStandardMaterial({ map: mochilaMat(), roughness: 0.6 });
    _moch = [lado, lado, lado, lado, lado, costas];
  }
  return (
    <group>
      <mesh position={[0, 1.15, -0.95]} material={_moch} castShadow geometry={geoMoch} />
      {[-1, 1].map((s) => (
        <mesh key={s} position={[s * 0.55, 1.2, 0.02]} material={pretoOc}>
          <boxGeometry args={[0.22, 2.05, 1.06]} />
        </mesh>
      ))}
    </group>
  );
};
const geoMoch = new RoundedBoxGeometry(1.8, 1.7, 0.9, 3, 0.1);
// óculos redondos da Bia
const OculosBia: React.FC = () => (
  <group position={[0, 0.02, 0.66]}>
    {[-1, 1].map((s) => (
      <mesh key={s} position={[s * 0.27, 0, 0]}>
        <torusGeometry args={[0.19, 0.035, 8, 20]} />
        <meshStandardMaterial color="#e8433a" roughness={0.4} />
      </mesh>
    ))}
    <mesh>
      <boxGeometry args={[0.16, 0.035, 0.035]} />
      <meshStandardMaterial color="#e8433a" />
    </mesh>
  </group>
);
const vidroCiano = new THREE.MeshStandardMaterial({ color: "#7ff6ff", emissive: new THREE.Color("#2fd8f0"), emissiveIntensity: 0.6, transparent: true, opacity: 0.85, roughness: 0.1 });
// óculos de proteção da Ventania (na frente dos olhos)
const OculosVent: React.FC = () => (
  <group position={[0, 0.05, 0.66]}>
    <mesh material={pretoOc}>
      <boxGeometry args={[1.32, 0.34, 0.08]} />
    </mesh>
    {[-1, 1].map((s) => (
      <mesh key={s} position={[s * 0.3, 0, 0.05]} material={vidroCiano}>
        <boxGeometry args={[0.44, 0.24, 0.04]} />
      </mesh>
    ))}
  </group>
);
// turbinas nas costas (coordenadas do tronco). O giro vem de TURBINA.ang (definido pelo plano a cada quadro).
export const TURBINA = { ang: 0, brilho: 1, vira: 0 };
const carcaca = new THREE.MeshStandardMaterial({ color: "#2a2438", roughness: 0.35, metalness: 0.6 });
const anelCiano = new THREE.MeshStandardMaterial({ color: "#7ff6ff", emissive: new THREE.Color("#2fd8f0"), emissiveIntensity: 2.2, roughness: 0.2 });
const pas = new THREE.MeshStandardMaterial({ color: "#b8bcc8", roughness: 0.3, metalness: 0.7 });
const Turbina: React.FC = () => {
  const ref = useRef<THREE.Group>(null);
  useFrame(() => {
    if (ref.current) ref.current.rotation.z = TURBINA.ang;
    anelCiano.emissiveIntensity = 2.2 * TURBINA.brilho;
  });
  return (
    <group>
      <mesh rotation={[Math.PI / 2, 0, 0]} material={carcaca} castShadow>
        <cylinderGeometry args={[0.62, 0.7, 1.1, 20, 1, true]} />
      </mesh>
      <mesh rotation={[Math.PI / 2, 0, 0]} position={[0, 0, -0.55]} material={anelCiano}>
        <torusGeometry args={[0.6, 0.06, 8, 24]} />
      </mesh>
      <group ref={ref} position={[0, 0, -0.3]}>
        {[0, 1, 2, 3, 4, 5].map((k) => (
          <mesh key={k} rotation={[0, 0.45, (k * Math.PI) / 3]} position={[0, 0, 0]} material={pas}>
            <boxGeometry args={[0.12, 1.1, 0.03]} />
          </mesh>
        ))}
        <mesh rotation={[Math.PI / 2, 0, 0]} material={carcaca}>
          <cylinderGeometry args={[0.16, 0.16, 0.2, 12]} />
        </mesh>
      </group>
    </group>
  );
};
const Turbinas: React.FC = () => (
  <group>
    <mesh position={[0, 1.3, -0.62]} material={carcaca} castShadow>
      <boxGeometry args={[1.6, 1.2, 0.3]} />
    </mesh>
    {[-1, 1].map((s) => (
      <group key={s} position={[s * 0.95, 1.55, -1.25]} rotation={[0.15, s * 0.2 + TURBINA.vira * Math.PI, 0]}>
        <Turbina />
      </group>
    ))}
  </group>
);
// chapéus
const palha = new THREE.MeshStandardMaterial({ color: "#e8cf8a", roughness: 0.9 });
const ChapeuSol: React.FC = () => (
  <group position={[0, 0.6, 0]} rotation={[-0.08, 0, 0.06]}>
    <mesh material={palha} castShadow>
      <cylinderGeometry args={[1.25, 1.3, 0.05, 28]} />
    </mesh>
    <mesh position={[0, 0.22, 0]} material={palha} castShadow>
      <cylinderGeometry args={[0.6, 0.66, 0.42, 22]} />
    </mesh>
    <mesh position={[0, 0.07, 0]}>
      <cylinderGeometry args={[0.67, 0.67, 0.12, 22]} />
      <meshStandardMaterial color="#e05a8a" roughness={0.7} />
    </mesh>
  </group>
);
const ChapeuPescador: React.FC = () => (
  <group position={[0, 0.7, 0]}>
    <mesh material={capaMat()} castShadow>
      <cylinderGeometry args={[0.76, 1.05, 0.26, 24]} />
    </mesh>
    <mesh position={[0, 0.26, 0]} material={capaMat()} castShadow>
      <cylinderGeometry args={[0.66, 0.76, 0.3, 24]} />
    </mesh>
  </group>
);
let _capa: THREE.MeshStandardMaterial | null = null;
const capaMat = () => (_capa ??= new THREE.MeshStandardMaterial({ color: "#f2c12e", roughness: 0.6 }));
const OculosSol: React.FC = () => (
  <group position={[0, 0.06, 0.66]}>
    <mesh material={pretoOc}>
      <boxGeometry args={[1.2, 0.07, 0.05]} />
    </mesh>
    {[-1, 1].map((s) => (
      <mesh key={s} position={[s * 0.28, -0.06, 0.02]} material={pretoOc}>
        <boxGeometry args={[0.42, 0.24, 0.04]} />
      </mesh>
    ))}
  </group>
);
const apito = new THREE.MeshStandardMaterial({ color: "#ffd23a", roughness: 0.4 });

// ---------- montagem ----------
type Roupa = { frente: Paint; lado: Paint; manga: Paint; perna: Paint; topo: string; base: string; pele: string };
function corpo(k: string, r: Roupa): Omit<Spec, "nome" | "cabelo"> {
  const f = mat(`h-${k}-tf`, r.frente);
  const l = mat(`h-${k}-ts`, r.lado);
  const a = mat(`h-${k}-arm`, r.manga);
  const p = mat(`h-${k}-leg`, r.perna);
  return { pele: r.pele, tronco: six(l, solid(r.topo), solid(r.base), f, l), braco: six(a, solid(r.topo), solid(r.pele), a, a), perna: six(p, solid(r.base), solid("#2a1d14"), p, p) };
}
const mesh = (g: THREE.BufferGeometry) => <mesh geometry={g} material={matCabelo()} castShadow receiveShadow />;

let _e: Record<string, Spec> | null = null;
export function elenco3(): Record<string, Spec> {
  if (_e) return _e;
  const dc = cabeloDavi(4, { base: "#3a2416", ponta: "#7a4a2a" });
  const davi: Spec = {
    nome: "davi",
    ...corpo("davi", { frente: daviFrente, lado: daviLado, manga: daviManga, perna: daviPerna, topo: "#2f6fc4", base: "#b9a27a", pele: PELE_D }),
    cabelo: () => (
      <group>
        {mesh(dc)}
        <Bone />
      </group>
    ),
    acessorioTronco: <Mochila />,
  };
  // Davi sem mochila (em casa), de capacete (entrega na chuva), de máscara de papelão (herói)
  const daviCasa: Spec = { ...davi, nome: "daviCasa", acessorioTronco: undefined };
  const daviCapacete: Spec = {
    ...davi,
    nome: "daviCapacete",
    cabelo: () => (
      <group>
        {mesh(dc)}
        <Capacete />
      </group>
    ),
  };
  const daviMascara: Spec = {
    ...davi,
    nome: "daviMascara",
    acessorioTronco: undefined,
    cabelo: () => (
      <group>
        {mesh(dc)}
        <Bone />
        <MascaraPapelao />
      </group>
    ),
  };
  const daviMascaraCasa: Spec = { ...daviMascara, nome: "daviMascaraCasa" };
  const bc = cabeloBia(6, { base: "#2e1c12", ponta: "#6a4026" });
  const bia: Spec = {
    nome: "bia",
    ...corpo("bia", { frente: biaFrente, lado: biaLado, manga: biaManga, perna: biaPerna, topo: "#c9a4e8", base: "#4a7fc0", pele: PELE_B }),
    cabelo: () => (
      <group>
        {mesh(bc)}
        <OculosBia />
      </group>
    ),
  };
  const vc = cabeloVentania(8, { base: "#dfe6f2", ponta: "#ffffff" });
  const ventania: Spec = {
    nome: "ventania",
    ...corpo("ventania", { frente: ventFrente, lado: ventLado, manga: ventManga, perna: ventPerna, topo: "#5b2a8a", base: "#5b2a8a", pele: "#f0c8a8" }),
    cabelo: () => (
      <group>
        {mesh(vc)}
        <OculosVent />
      </group>
    ),
    acessorioTronco: <Turbinas />,
  };
  ventania.braco = six(mat("h-vent-arm", ventManga), solid("#5b2a8a"), solid("#1b0e2e"), mat("h-vent-arm", ventManga), mat("h-vent-arm", ventManga));
  const mc = cabeloCachosCoque(10, { base: "#2a1a10", ponta: "#5a3620" });
  const mae: Spec = {
    nome: "mae",
    ...corpo("mae3", { frente: enfermeira, lado: (c, w, h) => { c.fillStyle = "#5fa88a"; c.fillRect(0, 0, w, h); }, manga: mangaPele("#5fa88a", "#8a5a3e", 0.3), perna: shortsPerna("#5fa88a", "#8a5a3e", "#ffffff"), topo: "#5fa88a", base: "#5fa88a", pele: "#8a5a3e" }),
    cabelo: () => mesh(mc),
  };
  // perna inteira de calça para a mãe
  mae.perna = six(mat("h-mae-leg2", (c, w, h) => { c.fillStyle = "#5fa88a"; c.fillRect(0, 0, w, h); c.fillStyle = "#ffffff"; c.fillRect(0, h * 0.86, w, h * 0.14); }), solid("#5fa88a"), solid("#ffffff"), mat("h-mae-leg2", () => {}), mat("h-mae-leg2", () => {}));
  const sc = cabeloCurtinho(12, { base: "#2a2624", ponta: "#4a403a" });
  const salva: Spec = {
    nome: "salva",
    ...corpo("salva", { frente: regata("#e0342a", "#b97a4e", "SALVA-VIDAS"), lado: regata("#e0342a", "#b97a4e"), manga: mangaPele("#e0342a", "#b97a4e", 0.06), perna: shortsPerna("#ffd23a", "#b97a4e", "#b97a4e"), topo: "#e0342a", base: "#ffd23a", pele: "#b97a4e" }),
    cabelo: () => (
      <group>
        {mesh(sc)}
        <OculosSol />
      </group>
    ),
    acessorioTronco: (
      <mesh position={[0.2, 1.3, 0.55]} material={apito}>
        <boxGeometry args={[0.18, 0.1, 0.1]} />
      </mesh>
    ),
  };
  const voc = cabeloVovo(14, { base: "#d8d4ce", ponta: "#ffffff" });
  const vovo: Spec = {
    nome: "vovo",
    ...corpo("vovo", { frente: maioFlor, lado: maioFlor, manga: mangaPele("#e05a8a", "#a8693f", 0.05), perna: shortsPerna("#e05a8a", "#a8693f", "#ffffff"), topo: "#e05a8a", base: "#e05a8a", pele: "#a8693f" }),
    cabelo: () => (
      <group>
        {mesh(voc)}
        <ChapeuSol />
      </group>
    ),
  };
  const svc = cabeloCurtinho(16, { base: "#3a2414", ponta: "#5a3a22" });
  const sorveteiro: Spec = {
    nome: "sorveteiro",
    ...corpo("sorveteiro", { frente: regata("#f4f2ec", "#d99a68", "SORVETE"), lado: regata("#f4f2ec", "#d99a68"), manga: mangaPele("#f4f2ec", "#d99a68", 0.3), perna: shortsPerna("#3a5a8a", "#d99a68"), topo: "#f4f2ec", base: "#3a5a8a", pele: "#d99a68" }),
    cabelo: () => (
      <group>
        {mesh(svc)}
        <Bone cor={new THREE.MeshStandardMaterial({ color: "#3fa0d8", roughness: 0.6 })} aba={1} />
      </group>
    ),
  };
  const suc = cabeloSurfista(18, { base: "#b88a3a", ponta: "#f2d88a" });
  const surfista: Spec = {
    nome: "surfista",
    ...corpo("surfista", { frente: (c, w, h) => { c.fillStyle = "#d9a06a"; c.fillRect(0, 0, w, h); noise(c, w, h, 351, 0.04); c.strokeStyle = "rgba(120,70,40,0.35)"; c.lineWidth = 3; c.beginPath(); c.moveTo(w * 0.5, h * 0.3); c.lineTo(w * 0.5, h * 0.8); c.stroke(); }, lado: (c, w, h) => { c.fillStyle = "#d9a06a"; c.fillRect(0, 0, w, h); }, manga: mangaPele("#d9a06a", "#d9a06a", 0), perna: shortsPerna("#2fa0a0", "#d9a06a", "#d9a06a"), topo: "#d9a06a", base: "#2fa0a0", pele: "#d9a06a" }),
    cabelo: () => mesh(suc),
  };
  const pc = cabeloCurtinho(20, { base: "#34302c", ponta: "#5a4a3e" });
  const pescador: Spec = {
    nome: "pescador",
    ...corpo("pescador", { frente: capaChuva, lado: capaChuva, manga: mangaPele("#f2c12e", "#a8693f", 0.85), perna: shortsPerna("#3a4a5a", "#a8693f", "#2a2a2a"), topo: "#f2c12e", base: "#3a4a5a", pele: "#a8693f" }),
    cabelo: () => (
      <group>
        {mesh(pc)}
        <ChapeuPescador />
      </group>
    ),
  };
  const CAB_B = [cabeloCurtinho, cabeloSurfista, cabeloCachosCoque, cabeloBia, cabeloCurtinho, cabeloVovo];
  const PELES = ["#e7b07a", "#c78456", "#a8693f", "#f0c393", "#8a5a3e", "#d99a68"];
  const ROUPAS = ["#2fa0d8", "#ff8a3a", "#3fae7a", "#e05a8a", "#f2c12e", "#8a5ad8", "#e8433a", "#4fd0c0"];
  const CABS: [string, string][] = [["#2a1a10", "#5a3620"], ["#1b1b1b", "#3a3030"], ["#b88a3a", "#f2d88a"], ["#6a3a1f", "#a0602a"], ["#d8d4ce", "#ffffff"], ["#3a2414", "#7a4a2a"]];
  const banhistas: Record<string, Spec> = {};
  for (let i = 0; i < 10; i++) {
    const pele = PELES[i % PELES.length];
    const cor = ROUPAS[(i * 3) % ROUPAS.length];
    const cor2 = ROUPAS[(i * 5 + 2) % ROUPAS.length];
    const g = CAB_B[i % CAB_B.length](30 + i, { base: CABS[i % CABS.length][0], ponta: CABS[i % CABS.length][1] });
    banhistas[`banhista${i}`] = {
      nome: `banhista${i}`,
      ...corpo(`banh${i}`, { frente: regata(cor, pele), lado: regata(cor, pele), manga: mangaPele(cor, pele, 0.06), perna: shortsPerna(cor2, pele, pele), topo: cor, base: cor2, pele }),
      cabelo: () => mesh(g),
    };
  }
  _e = { ...banhistas, davi, daviCasa, daviCapacete, daviMascara, daviMascaraCasa, bia, ventania, mae, salva, vovo, sorveteiro, surfista, pescador };
  return _e;
}
export const ESC3 = (k: string) => (k === "bia" ? 0.8 : k.startsWith("davi") ? 0.94 : 1);
export const LARG3 = (k: string) => (k === "vovo" ? 1.05 : 1);
