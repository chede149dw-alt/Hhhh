// Elenco do filme 4 "O Ovo Que Não Chocou": roupas de inverno com volume (gola de pelo, cachecol, barra de pelo).
import * as THREE from "three";
import React from "react";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { mat, solid, noise, pesponto, Paint, Spec } from "../bussola/Boneco";
import { matCabelo, cabeloEspetado, cabeloTranca, cabeloVelho, barba } from "../bussola/lib/cabelo";
import { cabeloCurtinho, cabeloCachosCoque } from "../heroi/cabelos";

const six = (l: THREE.Material, top: THREE.Material, bot: THREE.Material, f: THREE.Material, b: THREE.Material) => [l, l, top, bot, f, b];
const rbc = new Map<string, THREE.BufferGeometry>();
const rb = (w: number, h: number, d: number, r = 0.08) => {
  const k = `${w},${h},${d},${r}`;
  if (!rbc.has(k)) rbc.set(k, new RoundedBoxGeometry(w, h, d, 3, r));
  return rbc.get(k)!;
};
const mc = new Map<string, THREE.MeshStandardMaterial>();
const M = (c: string, r = 0.8, e?: string, ei = 1) => {
  const k = `${c}|${r}|${e}|${ei}`;
  if (!mc.has(k)) mc.set(k, new THREE.MeshStandardMaterial({ color: c, roughness: r, emissive: new THREE.Color(e ?? "#000"), emissiveIntensity: e ? ei : 0 }));
  return mc.get(k)!;
};

// ---------- pinturas ----------
const parka =
  (cor: string, escuro: string, ziper = true, botoes = false): Paint =>
  (ctx, w, h) => {
    ctx.fillStyle = cor;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, cor.length * 13, 0.07);
    // costuras acolchoadas
    ctx.strokeStyle = escuro;
    ctx.lineWidth = 4;
    for (let y = h * 0.28; y < h * 0.9; y += h * 0.17) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.quadraticCurveTo(w / 2, y + h * 0.025, w, y);
      ctx.stroke();
    }
    if (ziper) {
      ctx.fillStyle = "#d8d4cc";
      ctx.fillRect(w * 0.485, h * 0.1, w * 0.03, h * 0.82);
    }
    if (botoes) {
      ctx.fillStyle = "#e8c070";
      for (let y = 0.3; y < 0.9; y += 0.18) {
        ctx.beginPath();
        ctx.arc(w * 0.5, h * y, w * 0.035, 0, 7);
        ctx.fill();
      }
    }
    // bolsos
    ctx.strokeStyle = escuro;
    ctx.lineWidth = 5;
    ctx.strokeRect(w * 0.1, h * 0.62, w * 0.26, h * 0.18);
    ctx.strokeRect(w * 0.64, h * 0.62, w * 0.26, h * 0.18);
    // cinto
    ctx.fillStyle = "#5a3a22";
    ctx.fillRect(0, h * 0.84, w, h * 0.06);
    ctx.fillStyle = "#e8c070";
    ctx.fillRect(w * 0.45, h * 0.835, w * 0.1, h * 0.07);
  };
const parkaLado =
  (cor: string, escuro: string): Paint =>
  (ctx, w, h) => {
    ctx.fillStyle = cor;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, cor.length * 7, 0.07);
    ctx.strokeStyle = escuro;
    ctx.lineWidth = 4;
    for (let y = h * 0.28; y < h * 0.9; y += h * 0.17) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(w, y);
      ctx.stroke();
    }
    ctx.fillStyle = "#5a3a22";
    ctx.fillRect(0, h * 0.84, w, h * 0.06);
  };
const manga =
  (cor: string, escuro: string, luva: string): Paint =>
  (ctx, w, h) => {
    ctx.fillStyle = cor;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 5, 0.07);
    ctx.strokeStyle = escuro;
    ctx.lineWidth = 4;
    for (let y = h * 0.2; y < h * 0.75; y += h * 0.16) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(w, y);
      ctx.stroke();
    }
    ctx.fillStyle = "#f4f0e8";
    ctx.fillRect(0, h * 0.72, w, h * 0.08);
    ctx.fillStyle = luva;
    ctx.fillRect(0, h * 0.8, w, h * 0.2);
  };
const calca =
  (cor: string, bota: string): Paint =>
  (ctx, w, h) => {
    ctx.fillStyle = cor;
    ctx.fillRect(0, 0, w, h * 0.6);
    noise(ctx, w, h * 0.6, 9, 0.07);
    pesponto(ctx, w * 0.5, 0, w * 0.5, h * 0.58, "rgba(0,0,0,0.25)", 3);
    ctx.fillStyle = "#f4f0e8";
    ctx.fillRect(0, h * 0.56, w, h * 0.1);
    ctx.fillStyle = bota;
    ctx.fillRect(0, h * 0.66, w, h * 0.34);
    ctx.fillStyle = "rgba(0,0,0,0.25)";
    ctx.fillRect(0, h * 0.94, w, h * 0.06);
  };

// ---------- acessórios (coordenadas do tronco: y 0..2, z -0.5..0.5) ----------
const pelo = () => M("#f6f2ea", 1);
const GolaPelo: React.FC<{ cor?: string; larg?: number }> = ({ cor = "#f6f2ea", larg = 1 }) => (
  <group position={[0, 2.02, 0]}>
    <mesh rotation={[Math.PI / 2, 0, 0]} scale={[larg, 1, 1]} material={M(cor, 1)} castShadow>
      <torusGeometry args={[0.72, 0.26, 10, 22]} />
    </mesh>
    {Array.from({ length: 10 }, (_, i) => {
      const a = (i / 10) * Math.PI * 2;
      return (
        <mesh key={i} position={[Math.cos(a) * 0.72 * larg, -0.05 + (i % 2) * 0.06, Math.sin(a) * 0.72]} material={M(cor, 1)} castShadow>
          <icosahedronGeometry args={[0.24, 0]} />
        </mesh>
      );
    })}
  </group>
);
const BarraPelo: React.FC<{ larg?: number; cor?: string }> = ({ larg = 1, cor = "#f6f2ea" }) => (
  <mesh position={[0, 0.08, 0]} geometry={rb(2.16 * larg, 0.26, 1.16, 0.12)} material={M(cor, 1)} castShadow />
);
const Cachecol: React.FC<{ cor: string; cor2?: string }> = ({ cor, cor2 }) => (
  <group>
    <mesh position={[0, 1.95, 0]} rotation={[Math.PI / 2, 0, 0]} material={M(cor, 0.9)} castShadow>
      <torusGeometry args={[0.68, 0.18, 8, 20]} />
    </mesh>
    <mesh position={[0.42, 1.45, 0.56]} rotation={[0.1, 0, -0.12]} geometry={rb(0.34, 0.95, 0.1, 0.04)} material={M(cor2 ?? cor, 0.9)} castShadow />
  </group>
);
const Capa: React.FC = () => (
  <group>
    <mesh position={[0, 0.55, -0.6]} rotation={[0.08, 0, 0]} geometry={rb(2.5, 2.9, 0.12, 0.05)} material={M("#6a4428", 1)} castShadow />
    <GolaPelo cor="#d8cbb8" larg={1.25} />
  </group>
);
// gorro com orelheiras (coordenadas da cabeça)
const Gorro: React.FC<{ cor: string }> = ({ cor }) => (
  <group position={[0, 0.42, 0]}>
    <mesh scale={[0.74, 0.55, 0.74]} material={M(cor, 0.9)} castShadow>
      <sphereGeometry args={[1, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2]} />
    </mesh>
    <mesh position={[0, 0.02, 0]} rotation={[Math.PI / 2, 0, 0]} material={pelo()} castShadow>
      <torusGeometry args={[0.72, 0.1, 6, 20]} />
    </mesh>
    {[-1, 1].map((s) => (
      <mesh key={s} position={[s * 0.68, -0.42, 0.02]} geometry={rb(0.12, 0.6, 0.42, 0.05)} material={M(cor, 0.9)} castShadow />
    ))}
    <mesh position={[0, 0.6, 0]} material={pelo()} castShadow>
      <icosahedronGeometry args={[0.16, 1]} />
    </mesh>
  </group>
);
const ChapeuPele: React.FC = () => (
  <group position={[0, 0.58, 0]}>
    <mesh material={M("#8a6a4a", 1)} castShadow>
      <cylinderGeometry args={[0.72, 0.74, 0.42, 18]} />
    </mesh>
    <mesh position={[0, -0.18, 0]} rotation={[Math.PI / 2, 0, 0]} material={M("#d8cbb8", 1)} castShadow>
      <torusGeometry args={[0.74, 0.12, 6, 20]} />
    </mesh>
  </group>
);

type Roupa = { frente: Paint; lado: Paint; manga: Paint; perna: Paint; topo: string; base: string; pele: string };
function corpo(k: string, r: Roupa): Omit<Spec, "nome" | "cabelo"> {
  const f = mat(`o-${k}-tf`, r.frente);
  const l = mat(`o-${k}-ts`, r.lado);
  const a = mat(`o-${k}-arm`, r.manga);
  const p = mat(`o-${k}-leg`, r.perna);
  return { pele: r.pele, tronco: six(l, solid(r.topo), solid(r.base), f, l), braco: six(a, solid(r.topo), solid(r.pele), a, a), perna: six(p, solid(r.base), solid("#2a1d14"), p, p) };
}
const hm = (g: THREE.BufferGeometry) => <mesh geometry={g} material={matCabelo()} castShadow receiveShadow />;

let _e: Record<string, Spec> | null = null;
export function elenco4(): Record<string, Spec> {
  if (_e) return _e;
  const kc = cabeloEspetado(7, { base: "#16161c", ponta: "#3a3a52" });
  const kai: Spec = {
    nome: "kai",
    ...corpo("kai", { frente: parka("#d8342a", "#9a1e18"), lado: parkaLado("#d8342a", "#9a1e18"), manga: manga("#d8342a", "#9a1e18", "#3a2a20"), perna: calca("#3a4a6a", "#6a4428"), topo: "#d8342a", base: "#3a4a6a", pele: "#e2a878" }),
    cabelo: () => hm(kc),
    acessorioTronco: (
      <group>
        <GolaPelo />
        <BarraPelo />
        <mesh position={[-0.42, 1.45, 0.56]} rotation={[0.1, 0, 0.1]} geometry={rb(0.3, 0.9, 0.08, 0.04)} material={M("#f2c12e", 0.9)} castShadow />
      </group>
    ),
  };
  const tc = cabeloCurtinho(9, { base: "#7a4a22", ponta: "#a8682e" });
  const tito: Spec = {
    nome: "tito",
    ...corpo("tito", { frente: parka("#3f9a5a", "#2a6a3a", false, true), lado: parkaLado("#3f9a5a", "#2a6a3a"), manga: manga("#3f9a5a", "#2a6a3a", "#c8643a"), perna: calca("#6a4a3a", "#3a2a20"), topo: "#3f9a5a", base: "#6a4a3a", pele: "#f0c393" }),
    cabelo: () => (
      <group>
        {hm(tc)}
        <Gorro cor="#e8a83a" />
      </group>
    ),
    acessorioTronco: <BarraPelo larg={1.2} cor="#e8dcc8" />,
  };
  const lc = cabeloTranca(11, { base: "#5a2e18", ponta: "#8a4a28" });
  const lina: Spec = {
    nome: "lina",
    ...corpo("lina", { frente: parka("#2f6fc4", "#1f4a8a"), lado: parkaLado("#2f6fc4", "#1f4a8a"), manga: manga("#2f6fc4", "#1f4a8a", "#f4f0e8"), perna: calca("#f4f0e8", "#5a3a22"), topo: "#2f6fc4", base: "#f4f0e8", pele: "#c98a5e" }),
    cabelo: () => hm(lc),
    acessorioTronco: (
      <group>
        <GolaPelo cor="#cfe0f2" />
        <BarraPelo cor="#cfe0f2" />
      </group>
    ),
  };
  const bc = cabeloCurtinho(13, { base: "#2a1a10", ponta: "#5a3620" });
  const bento: Spec = {
    nome: "bento",
    ...corpo("bento", { frente: parka("#8a5a3a", "#5a3a22", false, true), lado: parkaLado("#8a5a3a", "#5a3a22"), manga: manga("#8a5a3a", "#5a3a22", "#3a3a40"), perna: calca("#3a3a40", "#2a1d14"), topo: "#8a5a3a", base: "#3a3a40", pele: "#a8693f" }),
    cabelo: () => hm(bc),
    acessorioTronco: <Cachecol cor="#e8433a" cor2="#f4f0e8" />,
  };
  const vc = cabeloVelho(15, { base: "#e8e4dc", ponta: "#ffffff" });
  const bb = barba(16, { base: "#e8e4dc", ponta: "#ffffff" });
  const chefe: Spec = {
    nome: "chefe",
    ...corpo("chefe", { frente: parka("#5a4a6a", "#3a2a4a", false, true), lado: parkaLado("#5a4a6a", "#3a2a4a"), manga: manga("#5a4a6a", "#3a2a4a", "#6a4428"), perna: calca("#4a3a2a", "#2a1d14"), topo: "#5a4a6a", base: "#4a3a2a", pele: "#e0b088" }),
    cabelo: () => (
      <group>
        {hm(vc)}
        {hm(bb)}
        <ChapeuPele />
      </group>
    ),
    acessorioTronco: <Capa />,
  };
  // aldeões variados
  const CORES = ["#c8643a", "#3f7aa8", "#7a5aa8", "#5a8a3a", "#a83a5a", "#3a8a8a"];
  const povo: Record<string, Spec> = {};
  for (let i = 0; i < 6; i++) {
    const cor = CORES[i];
    const g = (i % 2 ? cabeloCachosCoque : cabeloCurtinho)(40 + i, { base: ["#2a1a10", "#6a3a1f", "#1b1b1b", "#a36a2c"][i % 4], ponta: "#5a3a22" });
    const pele = ["#e7b07a", "#c78456", "#a8693f", "#f0c393", "#8a5a3e", "#d99a68"][i];
    povo[`aldeao${i}`] = {
      nome: `aldeao${i}`,
      ...corpo(`ald${i}`, { frente: parka(cor, "rgba(0,0,0,0.35)", i % 2 === 0, i % 2 === 1), lado: parkaLado(cor, "rgba(0,0,0,0.35)"), manga: manga(cor, "rgba(0,0,0,0.35)", "#3a2a20"), perna: calca("#4a3a2a", "#2a1d14"), topo: cor, base: "#4a3a2a", pele }),
      cabelo: () => (
        <group>
          {hm(g)}
          {i % 3 === 0 && <Gorro cor={["#e8433a", "#f2c12e", "#3fae7a"][i % 3]} />}
        </group>
      ),
      acessorioTronco: i % 2 ? <GolaPelo /> : <Cachecol cor={["#f2c12e", "#3fae7a", "#e8433a"][i % 3]} />,
    };
  }
  _e = { kai, tito, lina, bento, chefe, ...povo };
  return _e;
}
export const ESC4 = (k: string) => (k === "chefe" ? 1.12 : k === "bento" ? 1.06 : k === "tito" ? 0.86 : k.startsWith("aldeao") ? 1.05 : 0.95);
export const LARG4 = (k: string) => (k === "tito" ? 1.18 : k === "bento" ? 1.15 : k === "chefe" ? 1.08 : 1);
