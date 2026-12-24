// Elenco do filme 5 "A Chamada": turma de escola pública com uniforme, professor Abel e Caio (de giz e de carne e osso).
import * as THREE from "three";
import React from "react";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { mat, solid, noise, pesponto, Paint, Spec } from "../bussola/Boneco";
import { matCabelo, cabeloEspetado, cabeloCoque, cabeloTranca } from "../bussola/lib/cabelo";
import { cabeloCurtinho, cabeloCachosCoque, cabeloBia, cabeloVentania, cabeloSurfista, cabeloVovo, cabeloDavi } from "../heroi/cabelos";
import { rng } from "../bussola/lib/util";

const six = (l: THREE.Material, top: THREE.Material, bot: THREE.Material, f: THREE.Material, b: THREE.Material) => [l, l, top, bot, f, b];
const rbc = new Map<string, THREE.BufferGeometry>();
const rb = (w: number, h: number, d: number, r = 0.08) => {
  const k = `${w},${h},${d},${r}`;
  if (!rbc.has(k)) rbc.set(k, new RoundedBoxGeometry(w, h, d, 3, r));
  return rbc.get(k)!;
};
const mc = new Map<string, THREE.MeshStandardMaterial>();
const M = (c: string, r = 0.8, metal = 0) => {
  const k = `${c}|${r}|${metal}`;
  if (!mc.has(k)) mc.set(k, new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: metal }));
  return mc.get(k)!;
};
const dobras = (ctx: CanvasRenderingContext2D, w: number, h: number, seed: number, a = 0.12) => {
  const r = rng(seed);
  for (let i = 0; i < 7; i++) {
    const x = r() * w,
      y = h * (0.3 + r() * 0.6);
    const g = ctx.createLinearGradient(x - 26, y, x + 26, y);
    g.addColorStop(0, "rgba(0,0,0,0)");
    g.addColorStop(0.5, `rgba(20,30,60,${a * (0.5 + r() * 0.5)})`);
    g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate((r() - 0.5) * 1.2);
    ctx.translate(-x, -y);
    ctx.fillStyle = g;
    ctx.fillRect(x - 26, y - h * 0.16, 52, h * 0.32);
    ctx.restore();
  }
};
// ---------- uniforme: camiseta branca, gola e punho azuis, brasão ----------
const AZ = "#1f5fb8",
  AZ2 = "#163f80";
const brasao = (ctx: CanvasRenderingContext2D, x: number, y: number, s: number) => {
  ctx.fillStyle = AZ;
  ctx.beginPath();
  ctx.moveTo(x - s, y - s);
  ctx.lineTo(x + s, y - s);
  ctx.lineTo(x + s, y + s * 0.2);
  ctx.quadraticCurveTo(x + s * 0.8, y + s, x, y + s * 1.35);
  ctx.quadraticCurveTo(x - s * 0.8, y + s, x - s, y + s * 0.2);
  ctx.fill();
  ctx.strokeStyle = "#f2c12e";
  ctx.lineWidth = s * 0.16;
  ctx.stroke();
  ctx.fillStyle = "#fff";
  ctx.fillRect(x - s * 0.6, y - s * 0.4, s * 0.54, s * 0.8);
  ctx.fillRect(x + s * 0.06, y - s * 0.4, s * 0.54, s * 0.8);
};
const camisa =
  (pele: string, casaco?: [string, string]): Paint =>
  (ctx, w, h) => {
    ctx.fillStyle = "#f3f5f8";
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 11, 0.04);
    dobras(ctx, w, h, pele.length * 31 + (casaco ? 5 : 0));
    // gola redonda
    ctx.fillStyle = AZ;
    ctx.beginPath();
    ctx.arc(w / 2, -h * 0.02, w * 0.21, 0, 7);
    ctx.fill();
    ctx.fillStyle = pele;
    ctx.beginPath();
    ctx.arc(w / 2, -h * 0.03, w * 0.155, 0, 7);
    ctx.fill();
    brasao(ctx, w * (casaco ? 0.6 : 0.7), h * 0.33, w * 0.065);
    // faixa azul do lado
    ctx.fillStyle = AZ;
    ctx.fillRect(0, 0, w * 0.035, h);
    ctx.fillRect(w * 0.965, 0, w * 0.035, h);
    if (casaco) {
      const [c, e] = casaco;
      for (const s of [0, 1]) {
        ctx.fillStyle = c;
        ctx.beginPath();
        ctx.moveTo(s ? w : 0, 0);
        ctx.lineTo(s ? w * 0.66 : w * 0.34, 0);
        ctx.quadraticCurveTo(s ? w * 0.74 : w * 0.26, h * 0.5, s ? w * 0.7 : w * 0.3, h);
        ctx.lineTo(s ? w : 0, h);
        ctx.fill();
        ctx.strokeStyle = "#d8dde6";
        ctx.lineWidth = 6;
        ctx.beginPath();
        ctx.moveTo(s ? w * 0.66 : w * 0.34, 0);
        ctx.quadraticCurveTo(s ? w * 0.74 : w * 0.26, h * 0.5, s ? w * 0.7 : w * 0.3, h);
        ctx.stroke();
        ctx.strokeStyle = e;
        ctx.lineWidth = 6;
        ctx.beginPath();
        ctx.moveTo(s ? w * 0.94 : w * 0.06, h * 0.62);
        ctx.lineTo(s ? w * 0.8 : w * 0.2, h * 0.78);
        ctx.stroke();
        ctx.fillStyle = e;
        ctx.fillRect(s ? w * 0.7 : 0, h * 0.92, w * 0.3, h * 0.08);
      }
    }
  };
const camisaLado =
  (casaco?: [string, string]): Paint =>
  (ctx, w, h) => {
    ctx.fillStyle = casaco ? casaco[0] : "#f3f5f8";
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 12, 0.05);
    dobras(ctx, w, h, 77);
    if (casaco) {
      ctx.fillStyle = casaco[1];
      ctx.fillRect(0, h * 0.92, w, h * 0.08);
    } else {
      ctx.fillStyle = AZ;
      ctx.fillRect(w * 0.42, 0, w * 0.16, h);
    }
  };
const manga =
  (pele: string, casaco?: [string, string]): Paint =>
  (ctx, w, h) => {
    ctx.fillStyle = pele;
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = casaco ? casaco[0] : "#f3f5f8";
    const m = casaco ? 0.78 : 0.4;
    ctx.fillRect(0, 0, w, h * m);
    noise(ctx, w, h * m, 14, 0.05);
    dobras(ctx, w, h * m, 91);
    ctx.fillStyle = casaco ? casaco[1] : AZ;
    ctx.fillRect(0, h * (m - 0.06), w, h * 0.06);
  };
const calca =
  (tenis: string, saia = false, pele = "#e2a878"): Paint =>
  (ctx, w, h) => {
    ctx.fillStyle = AZ2;
    ctx.fillRect(0, 0, w, h * 0.8);
    noise(ctx, w, h * 0.8, 15, 0.05);
    dobras(ctx, w, h * 0.8, 33, 0.2);
    ctx.fillStyle = "#eef2f8";
    ctx.fillRect(w * 0.46, 0, w * 0.035, h * 0.78);
    ctx.fillRect(w * 0.52, 0, w * 0.035, h * 0.78);
    if (saia) {
      ctx.fillStyle = pele;
      ctx.fillRect(0, h * 0.42, w, h * 0.24);
      ctx.fillStyle = "#ffffff";
      ctx.fillRect(0, h * 0.64, w, h * 0.16);
    }
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(0, h * 0.78, w, h * 0.03);
    ctx.fillStyle = tenis;
    ctx.fillRect(0, h * 0.8, w, h * 0.2);
    ctx.fillStyle = "#ffffff";
    for (let i = 0; i < 3; i++) ctx.fillRect(w * 0.34, h * (0.82 + i * 0.035), w * 0.32, h * 0.014);
    ctx.fillRect(0, h * 0.94, w, h * 0.06);
  };
// ---------- professor: jaleco branco, camisa azul, gravata ----------
const profFrente: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#e9edf0";
  ctx.fillRect(0, 0, w, h);
  noise(ctx, w, h, 21, 0.04);
  dobras(ctx, w, h, 5);
  ctx.fillStyle = "#7fa6d8";
  ctx.beginPath();
  ctx.moveTo(w * 0.3, 0);
  ctx.lineTo(w * 0.7, 0);
  ctx.lineTo(w * 0.53, h * 0.55);
  ctx.lineTo(w * 0.47, h * 0.55);
  ctx.fill();
  ctx.fillStyle = "#a83a3a";
  ctx.beginPath();
  ctx.moveTo(w * 0.46, h * 0.02);
  ctx.lineTo(w * 0.54, h * 0.02);
  ctx.lineTo(w * 0.525, h * 0.1);
  ctx.lineTo(w * 0.55, h * 0.42);
  ctx.lineTo(w * 0.5, h * 0.5);
  ctx.lineTo(w * 0.45, h * 0.42);
  ctx.lineTo(w * 0.475, h * 0.1);
  ctx.fill();
  ctx.strokeStyle = "#a9b4bd";
  ctx.lineWidth = 6;
  ctx.beginPath();
  ctx.moveTo(w * 0.3, 0);
  ctx.lineTo(w * 0.5, h * 0.58);
  ctx.lineTo(w * 0.7, 0);
  ctx.moveTo(w * 0.5, h * 0.58);
  ctx.lineTo(w * 0.5, h);
  ctx.stroke();
  ctx.strokeRect(w * 0.64, h * 0.32, w * 0.22, h * 0.2);
  ctx.strokeRect(w * 0.08, h * 0.68, w * 0.3, h * 0.24);
  ctx.strokeRect(w * 0.62, h * 0.68, w * 0.3, h * 0.24);
  ctx.fillStyle = "#1f5fb8";
  ctx.fillRect(w * 0.7, h * 0.26, w * 0.025, h * 0.12);
  ctx.fillStyle = "#c83a3a";
  ctx.fillRect(w * 0.76, h * 0.27, w * 0.025, h * 0.11);
  // giz na roupa
  const r = rng(4);
  for (let i = 0; i < 40; i++) {
    ctx.fillStyle = `rgba(255,255,255,${0.4 * r()})`;
    ctx.fillRect(r() * w, h * (0.5 + r() * 0.5), 20 * r(), 5);
  }
};
const profLado: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#e9edf0";
  ctx.fillRect(0, 0, w, h);
  noise(ctx, w, h, 22, 0.04);
  dobras(ctx, w, h, 9);
};
const profManga: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#e9edf0";
  ctx.fillRect(0, 0, w, h * 0.82);
  dobras(ctx, w, h * 0.8, 19);
  ctx.fillStyle = "#c2ccd4";
  ctx.fillRect(0, h * 0.76, w, h * 0.06);
  ctx.fillStyle = "#c98a5e";
  ctx.fillRect(0, h * 0.82, w, h * 0.18);
};
const profPerna: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#e4e8ec";
  ctx.fillRect(0, 0, w, h * 0.32);
  ctx.fillStyle = "#4a4238";
  ctx.fillRect(0, h * 0.32, w, h * 0.5);
  noise(ctx, w, h * 0.8, 23, 0.05);
  pesponto(ctx, w * 0.5, h * 0.33, w * 0.5, h * 0.8, "rgba(0,0,0,0.3)", 3);
  ctx.fillStyle = "#2a1a12";
  ctx.fillRect(0, h * 0.82, w, h * 0.18);
};
// ---------- Caio 1986: camisa social, suspensório, bermuda, meião ----------
const caioFrente =
  (g: boolean): Paint =>
  (ctx, w, h) => {
    ctx.fillStyle = g ? "#cfd6dc" : "#fbf6e8";
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 31, 0.05);
    dobras(ctx, w, h, 15);
    const sus = g ? "#8d9aa6" : "#7a2f2a";
    ctx.fillStyle = sus;
    ctx.fillRect(w * 0.18, 0, w * 0.09, h * 0.84);
    ctx.fillRect(w * 0.73, 0, w * 0.09, h * 0.84);
    ctx.fillStyle = g ? "#f7fafc" : "#e8c070";
    ctx.fillRect(w * 0.175, h * 0.62, w * 0.1, h * 0.07);
    ctx.fillRect(w * 0.725, h * 0.62, w * 0.1, h * 0.07);
    // gola e gravatinha
    ctx.fillStyle = g ? "#eef2f5" : "#ffffff";
    ctx.beginPath();
    ctx.moveTo(w * 0.28, 0);
    ctx.lineTo(w * 0.5, h * 0.05);
    ctx.lineTo(w * 0.36, h * 0.17);
    ctx.fill();
    ctx.beginPath();
    ctx.moveTo(w * 0.72, 0);
    ctx.lineTo(w * 0.5, h * 0.05);
    ctx.lineTo(w * 0.64, h * 0.17);
    ctx.fill();
    ctx.fillStyle = g ? "#7f8c98" : "#1f3f78";
    ctx.beginPath();
    ctx.moveTo(w * 0.5, h * 0.08);
    ctx.lineTo(w * 0.38, h * 0.02);
    ctx.lineTo(w * 0.38, h * 0.15);
    ctx.lineTo(w * 0.62, h * 0.02);
    ctx.lineTo(w * 0.62, h * 0.15);
    ctx.fill();
    ctx.fillStyle = g ? "#9aa6b0" : "#d8cbb0";
    for (let y = 0.26; y < 0.8; y += 0.17) {
      ctx.beginPath();
      ctx.arc(w * 0.5, h * y, w * 0.022, 0, 7);
      ctx.fill();
    }
    ctx.fillStyle = g ? "#8d9aa6" : "#24344f";
    ctx.fillRect(0, h * 0.86, w, h * 0.14);
    if (g) rabisco(ctx, w, h, 41);
  };
// textura de giz: hachura e migalhas
function rabisco(ctx: CanvasRenderingContext2D, w: number, h: number, seed: number) {
  const r = rng(seed);
  ctx.lineCap = "round";
  for (let i = 0; i < 90; i++) {
    const x = r() * w,
      y = r() * h,
      l = 30 + r() * 80;
    ctx.strokeStyle = r() > 0.4 ? `rgba(255,255,255,${0.35 + r() * 0.4})` : `rgba(90,110,125,${0.12 + r() * 0.16})`;
    ctx.lineWidth = 2 + r() * 5;
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(x + l * 0.7, y - l);
    ctx.stroke();
  }
  for (let i = 0; i < 900; i++) {
    ctx.fillStyle = r() > 0.5 ? `rgba(255,255,255,${r() * 0.7})` : `rgba(70,90,105,${r() * 0.3})`;
    ctx.fillRect(r() * w, r() * h, 1 + r() * 4, 1 + r() * 4);
  }
}
const giz =
  (seed: number, base = "#d6dde2"): Paint =>
  (ctx, w, h) => {
    ctx.fillStyle = base;
    ctx.fillRect(0, 0, w, h);
    rabisco(ctx, w, h, seed);
  };
const caioPerna =
  (g: boolean): Paint =>
  (ctx, w, h) => {
    ctx.fillStyle = g ? "#9aa6b0" : "#24344f";
    ctx.fillRect(0, 0, w, h * 0.46);
    ctx.fillStyle = g ? "#e6ebee" : "#d99a68";
    ctx.fillRect(0, h * 0.46, w, h * 0.14);
    ctx.fillStyle = g ? "#f2f5f7" : "#fbf6e8";
    ctx.fillRect(0, h * 0.6, w, h * 0.22);
    ctx.fillStyle = g ? "#8d9aa6" : "#7a2f2a";
    ctx.fillRect(0, h * 0.62, w, h * 0.03);
    ctx.fillStyle = g ? "#a9b4bd" : "#2a1a12";
    ctx.fillRect(0, h * 0.82, w, h * 0.18);
    if (g) rabisco(ctx, w, h, 43);
    else noise(ctx, w, h, 32, 0.05);
  };
const caioManga =
  (g: boolean): Paint =>
  (ctx, w, h) => {
    ctx.fillStyle = g ? "#cfd6dc" : "#fbf6e8";
    ctx.fillRect(0, 0, w, h * 0.42);
    ctx.fillStyle = g ? "#aab5be" : "#d8cbb0";
    ctx.fillRect(0, h * 0.38, w, h * 0.04);
    ctx.fillStyle = g ? "#e6ebee" : "#d99a68";
    ctx.fillRect(0, h * 0.42, w, h * 0.58);
    if (g) rabisco(ctx, w, h, 44);
  };

// ---------- acessórios ----------
const Oculos: React.FC<{ cor?: string }> = ({ cor = "#2a2420" }) => (
  <group position={[0, -0.05, 0.68]}>
    {[-1, 1].map((s) => (
      <group key={s} position={[s * 0.17, 0.12, 0]}>
        <mesh material={M(cor, 0.4)}>
          <torusGeometry args={[0.145, 0.022, 8, 26]} />
        </mesh>
        <mesh position={[0, 0, -0.005]}>
          <circleGeometry args={[0.14, 24]} />
          <meshPhysicalMaterial color="#dff0ff" transparent opacity={0.16} roughness={0.05} />
        </mesh>
        <mesh position={[s * 0.3, 0.02, -0.12]} rotation={[0, s * 0.35, 0]} material={M(cor, 0.4)}>
          <boxGeometry args={[0.34, 0.03, 0.02]} />
        </mesh>
      </group>
    ))}
    <mesh position={[0, 0.14, 0]} material={M(cor, 0.4)}>
      <boxGeometry args={[0.07, 0.025, 0.02]} />
    </mesh>
  </group>
);
const Bigode: React.FC = () => (
  <group position={[0, -0.12, 0.66]}>
    {[-1, 1].map((s) => (
      <mesh key={s} position={[s * 0.12, 0, 0]} rotation={[0, 0, -s * 0.22]} material={M("#3a2c22", 0.9)} scale={[0.17, 0.065, 0.07]}>
        <sphereGeometry args={[1, 14, 8]} />
      </mesh>
    ))}
  </group>
);
const Capuz: React.FC<{ cor: string }> = ({ cor }) => (
  <group position={[0, 1.86, -0.46]} rotation={[0.5, 0, 0]}>
    <mesh scale={[0.82, 0.5, 0.4]} material={M(cor, 0.95)} castShadow>
      <sphereGeometry args={[1, 18, 12]} />
    </mesh>
    {[-1, 1].map((s) => (
      <mesh key={s} position={[s * 0.16, -0.32, 1.08]} rotation={[-0.42, 0, 0]} material={M("#ffffff", 0.9)}>
        <cylinderGeometry args={[0.022, 0.022, 0.5, 6]} />
      </mesh>
    ))}
  </group>
);
const Bone: React.FC<{ cor: string }> = ({ cor }) => (
  <group position={[0, 0.5, 0]}>
    <mesh material={M(cor, 0.85)} scale={[0.72, 0.42, 0.72]} castShadow>
      <sphereGeometry args={[1, 20, 10, 0, 7, 0, Math.PI / 2]} />
    </mesh>
    <mesh position={[0, 0.03, -0.72]} rotation={[0.15, 0, 0]} geometry={rb(0.9, 0.07, 0.56, 0.03)} material={M(cor, 0.85)} castShadow />
  </group>
);
const Tiara: React.FC<{ cor: string }> = ({ cor }) => (
  <mesh position={[0, 0.16, 0.1]} rotation={[0.2, 0, 0]} material={M(cor, 0.6)}>
    <torusGeometry args={[0.74, 0.05, 8, 30, Math.PI]} />
  </mesh>
);
export const Mochila: React.FC<{ cor: string; cor2?: string }> = ({ cor, cor2 = "#22262e" }) => (
  <group>
    <mesh geometry={rb(0.36, 0.42, 0.18, 0.07)} position={[0, 0.21, 0]} material={M(cor, 0.85)} castShadow receiveShadow />
    <mesh geometry={rb(0.28, 0.18, 0.08, 0.04)} position={[0, 0.13, 0.11]} material={M(cor, 0.8)} castShadow />
    <mesh geometry={rb(0.2, 0.018, 0.02, 0.006)} position={[0, 0.2, 0.155]} material={M(cor2)} />
    <mesh geometry={rb(0.3, 0.02, 0.02, 0.006)} position={[0, 0.34, 0.095]} material={M(cor2)} />
    <mesh position={[0, 0.43, 0]} material={M(cor2)}>
      <torusGeometry args={[0.05, 0.012, 6, 14]} />
    </mesh>
  </group>
);

type Roupa = { frente: Paint; costas?: Paint; lado: Paint; manga: Paint; perna: Paint; topo: string; base: string; sola: string; pele: string };
function corpo(k: string, r: Roupa): Omit<Spec, "nome" | "cabelo"> {
  const f = mat(`c5-${k}-tf`, r.frente);
  const l = mat(`c5-${k}-ts`, r.lado);
  const b = r.costas ? mat(`c5-${k}-tb`, r.costas) : l;
  const a = mat(`c5-${k}-arm`, r.manga);
  const p = mat(`c5-${k}-leg`, r.perna);
  return { pele: r.pele, tronco: six(l, solid(r.topo), solid(r.base), f, b), braco: six(a, solid(r.topo), solid(r.pele), a, a), perna: six(p, solid(r.base), solid(r.sola), p, p) };
}
const uniforme = (k: string, pele: string, tenis: string, casaco?: [string, string], saia = false) =>
  corpo(k, { frente: camisa(pele, casaco), lado: camisaLado(casaco), manga: manga(pele, casaco), perna: calca(tenis, saia, pele), topo: casaco ? casaco[0] : "#f3f5f8", base: AZ2, sola: "#e8e8e8", pele });
const hm = (g: THREE.BufferGeometry) => <mesh geometry={g} material={matCabelo()} castShadow receiveShadow />;

export const ALUNOS = 10;
// quem é quem na turma (para as mochilas e nomes no quadro)
export const TURMA: { nome: string; mochila: string }[] = [
  { nome: "Duda", mochila: "#e05a8a" },
  { nome: "Rafa", mochila: "#2f8fd0" },
  { nome: "Bia", mochila: "#8a5ad8" },
  { nome: "Juca", mochila: "#e8433a" },
  { nome: "Lia", mochila: "#3fae7a" },
  { nome: "Davi", mochila: "#ff8a3a" },
  { nome: "Nina", mochila: "#f2c12e" },
  { nome: "Igor", mochila: "#3a4a6a" },
  { nome: "Sol", mochila: "#4fd0c0" },
  { nome: "Beto", mochila: "#a83a5a" },
];
let _e: Record<string, Spec> | null = null;
export function elenco5(): Record<string, Spec> {
  if (_e) return _e;
  const tc = cabeloEspetado(17, { base: "#2a1a12", ponta: "#6a4026" });
  const PT = "#d99a68";
  const teo: Spec = {
    nome: "teo",
    ...uniforme("teo", PT, "#e8433a", ["#f0a81e", "#c07a10"]),
    cabelo: () => hm(tc),
    acessorioTronco: <Capuz cor="#e39a14" />,
  };
  const mc5 = cabeloSurfista(19, { base: "#2a1210", ponta: "#8a3c28" });
  const malu: Spec = {
    nome: "malu",
    ...uniforme("malu", "#a8693f", "#8a5ad8", ["#6a4fc0", "#4a349a"]),
    cabelo: () => (
      <group>
        {hm(mc5)}
        <Tiara cor="#ff6fae" />
      </group>
    ),
  };
  const pc = cabeloCurtinho(23, { base: "#3a3430", ponta: "#8a8078" });
  const prof: Spec = {
    nome: "prof",
    ...corpo("prof", { frente: profFrente, lado: profLado, manga: profManga, perna: profPerna, topo: "#e9edf0", base: "#4a4238", sola: "#1a120c", pele: "#c98a5e" }),
    cabelo: () => (
      <group>
        {hm(pc)}
        <Bigode />
        <Oculos />
      </group>
    ),
  };
  const cg = cabeloDavi(29, { base: "#b9c3cb", ponta: "#ffffff" });
  const cc = cabeloDavi(29, { base: "#5a3218", ponta: "#b06a34" });
  const topoCaio = (g: boolean, est: THREE.BufferGeometry) => (
    <group>
      {hm(est)}
      {hm(g ? topoG : topoC)}
    </group>
  );
  const topoG = cabeloCurtinho(31, { base: "#b9c3cb", ponta: "#ffffff" });
  const topoC = cabeloCurtinho(31, { base: "#5a3218", ponta: "#b06a34" });
  const caioGiz: Spec = {
    nome: "caioGiz",
    ...corpo("caiog", { frente: caioFrente(true), lado: giz(45), manga: caioManga(true), perna: caioPerna(true), topo: "#dfe5e9", base: "#9aa6b0", sola: "#8d9aa6", pele: "#e3e8ec" }),
    cabelo: () => topoCaio(true, cg),
  };
  const caio: Spec = {
    nome: "caio",
    ...corpo("caio", { frente: caioFrente(false), lado: (ctx, w, h) => { ctx.fillStyle = "#fbf6e8"; ctx.fillRect(0, 0, w, h); dobras(ctx, w, h, 8); ctx.fillStyle = "#24344f"; ctx.fillRect(0, h * 0.86, w, h * 0.14); }, manga: caioManga(false), perna: caioPerna(false), topo: "#fbf6e8", base: "#24344f", sola: "#1a120c", pele: PT }),
    cabelo: () => topoCaio(false, cc),
  };
  const caioNovo: Spec = { nome: "caioNovo", ...uniforme("caion", PT, "#3fae7a"), cabelo: () => topoCaio(false, cc) };
  // turma: cada um com pele, cabelo e detalhe próprios
  const T: { pele: string; tenis: string; casaco?: [string, string]; saia?: boolean; cab: THREE.BufferGeometry; extra?: React.ReactNode; tronco?: React.ReactNode }[] = [
    { pele: "#f0c393", tenis: "#e05a8a", saia: true, cab: cabeloTranca(51, { base: "#b0702a", ponta: "#f0c060" }), extra: <Tiara cor="#ff8ac0" /> },
    { pele: "#8a5a3e", tenis: "#2f8fd0", casaco: ["#2f8fd0", "#1f6aa0"], cab: cabeloVovo(52, { base: "#16100e", ponta: "#3a2a22" }) },
    { pele: "#c78456", tenis: "#8a5ad8", cab: cabeloBia(53, { base: "#3a1a10", ponta: "#8a4426" }), extra: <Oculos cor="#d83a6a" /> },
    { pele: "#e7b07a", tenis: "#f2c12e", cab: cabeloCurtinho(54, { base: "#1a1a22", ponta: "#3a3a4a" }), extra: <Bone cor="#e8433a" /> },
    { pele: "#f0c393", tenis: "#3fae7a", casaco: ["#3fae7a", "#2a7a54"], cab: cabeloCoque(55, { base: "#c84a1e", ponta: "#ff9a4a" }) },
    { pele: "#a8693f", tenis: "#ff8a3a", cab: cabeloVentania(56, { base: "#20140e", ponta: "#5a3a26" }) },
    { pele: "#7a4a32", tenis: "#f2c12e", saia: true, cab: cabeloBia(57, { base: "#120c0a", ponta: "#4a3024" }), extra: <Tiara cor="#f2c12e" /> },
    { pele: "#e7b07a", tenis: "#3a4a6a", casaco: ["#4a5a7a", "#2f3c56"], cab: cabeloVentania(58, { base: "#8a5a20", ponta: "#e8b860" }) },
    { pele: "#c78456", tenis: "#4fd0c0", cab: cabeloCachosCoque(59, { base: "#1a1014", ponta: "#5a3040" }) },
    { pele: "#f0c393", tenis: "#a83a5a", casaco: ["#c8483a", "#8a2a22"], cab: cabeloEspetado(60, { base: "#c8781e", ponta: "#ffcf6a" }), extra: <Oculos cor="#22262e" /> },
  ];
  const turma: Record<string, Spec> = {};
  T.forEach((a, i) => {
    turma[`al${i}`] = {
      nome: `al${i}`,
      ...uniforme(`al${i}`, a.pele, a.tenis, a.casaco, a.saia),
      cabelo: () => (
        <group>
          {hm(a.cab)}
          {a.extra}
        </group>
      ),
      acessorioTronco: a.casaco ? <Capuz cor={a.casaco[0]} /> : undefined,
    };
  });
  // Téo de giz (a virada)
  const tg = cabeloEspetado(17, { base: "#aab4bc", ponta: "#ffffff" });
  const teoGiz: Spec = {
    nome: "teoGiz",
    ...corpo("teog", { frente: (ctx, w, h) => { camisa("#e6ebee", ["#c3ccd3", "#97a3ad"])(ctx, w, h); ctx.globalCompositeOperation = "saturation"; ctx.fillStyle = "#888"; ctx.fillRect(0, 0, w, h); ctx.globalCompositeOperation = "source-over"; rabisco(ctx, w, h, 61); }, lado: giz(62, "#c3ccd3"), manga: giz(63, "#c9d1d7"), perna: giz(64, "#a4afb8"), topo: "#c3ccd3", base: "#9aa6b0", sola: "#8d9aa6", pele: "#e3e8ec" }),
    cabelo: () => hm(tg),
    acessorioTronco: <Capuz cor="#b8c2ca" />,
  };
  _e = { teo, teoGiz, malu, prof, caio, caioGiz, caioNovo, ...turma };
  return _e;
}
export const ESC5 = (k: string) => (k === "prof" ? 1.14 : k === "malu" ? 0.92 : k.startsWith("caio") ? 0.9 : k.startsWith("al") ? 0.88 + ((Number(k.slice(2)) * 7) % 5) * 0.022 : 0.93);
export const LARG5 = (k: string) => (k === "al3" ? 1.14 : k === "prof" ? 1.02 : 1);
