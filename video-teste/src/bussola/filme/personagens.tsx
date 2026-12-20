// Elenco novo do filme: Lia (trança + lenço azul), Ocos de capacete, figurantes, objetos de cena
// e a multidão instanciada (Ocos com capacete que cai e vira gente).
import * as THREE from "three";
import React, { useLayoutEffect, useMemo } from "react";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { elenco, Spec, mat, solid, six, tunicFront, tunicSide, sleeve, pants, noise, pesponto, faixaBordada, strawHat, Paint } from "../Boneco";
import { cabeloEspetado, cabeloCoque, cabeloVelho, cabeloTranca, barba, matCabelo, cabeloMultidao } from "../lib/cabelo";
import { canvasTex, plankTex } from "../lib/tex";
import { faceTex, Expr } from "../lib/rosto";
import { rng } from "../lib/util";

// ---------- capacete dos Ocos ----------
function capaceteFrenteTex(chave: boolean) {
  return canvasTex(`capFrente${chave}`, 512, 512, (ctx, w, h) => {
    const g = ctx.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, "#8a8c90");
    g.addColorStop(1, "#55575c");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 33, 0.12);
    // arranhões
    const r = rng(4);
    ctx.strokeStyle = "rgba(255,255,255,0.12)";
    ctx.lineWidth = 2;
    for (let i = 0; i < 22; i++) {
      const x = r() * w,
        y = r() * h;
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.lineTo(x + (r() - 0.5) * 60, y + (r() - 0.5) * 20);
      ctx.stroke();
    }
    // fenda do visor
    ctx.fillStyle = "#0b0b0e";
    ctx.fillRect(w * 0.12, h * 0.46, w * 0.76, h * 0.13);
    ctx.fillStyle = "rgba(255,255,255,0.18)";
    ctx.fillRect(w * 0.12, h * 0.59, w * 0.76, 4);
    // rebites em volta
    for (let i = 0; i < 10; i++) {
      for (const [x, y] of [
        [w * (0.06 + i * 0.098), h * 0.06],
        [w * (0.06 + i * 0.098), h * 0.94],
      ]) {
        const gg = ctx.createRadialGradient(x - 3, y - 3, 0, x, y, 11);
        gg.addColorStop(0, "#d8d8dc");
        gg.addColorStop(1, "#3a3b3f");
        ctx.fillStyle = gg;
        ctx.beginPath();
        ctx.arc(x, y, 10, 0, 7);
        ctx.fill();
      }
    }
    // a chave do Guardião gravada na testa
    if (chave) {
      ctx.save();
      ctx.translate(w * 0.5, h * 0.27);
      const desenho = (cor: string, dx: number, dy: number) => {
        ctx.strokeStyle = cor;
        ctx.lineWidth = 12;
        ctx.lineCap = "round";
        ctx.beginPath();
        ctx.arc(-70 + dx, dy, 34, 0, Math.PI * 2);
        ctx.moveTo(-36 + dx, dy);
        ctx.lineTo(90 + dx, dy);
        ctx.moveTo(60 + dx, dy);
        ctx.lineTo(60 + dx, dy + 30);
        ctx.moveTo(84 + dx, dy);
        ctx.lineTo(84 + dx, dy + 22);
        ctx.stroke();
      };
      desenho("rgba(255,255,255,0.35)", 0, 3);
      desenho("#2a2a2e", 0, 0);
      ctx.restore();
    }
  });
}
function capaceteLadoTex() {
  return canvasTex("capLado", 256, 256, (ctx, w, h) => {
    const g = ctx.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, "#808286");
    g.addColorStop(1, "#4d4f54");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 34, 0.12);
    ctx.fillStyle = "#3a3b3f";
    ctx.fillRect(0, h * 0.86, w, h * 0.14);
  });
}
let _capMats: THREE.Material[] | null = null;
let _olhoMat: THREE.MeshBasicMaterial | null = null;
function capMats() {
  if (!_capMats) {
    const lado = new THREE.MeshStandardMaterial({ map: capaceteLadoTex(), metalness: 0.65, roughness: 0.42 });
    const frente = new THREE.MeshStandardMaterial({ map: capaceteFrenteTex(true), metalness: 0.6, roughness: 0.45 });
    const topo = new THREE.MeshStandardMaterial({ color: "#77797e", metalness: 0.7, roughness: 0.38 });
    _capMats = [lado, lado, topo, lado, frente, lado];
  }
  return _capMats;
}
function olhoMat() {
  if (!_olhoMat) _olhoMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(1.6, 1.7, 1.8), toneMapped: false });
  return _olhoMat;
}
const capGeo = new RoundedBoxGeometry(1.46, 1.38, 1.46, 3, 0.16);
// capacete em coordenadas da cabeça (centro da cabeça = origem)
export const CapaceteOco: React.FC<{ olhos?: number }> = ({ olhos = 1 }) => (
  <group position={[0, 0.06, 0]}>
    <mesh geometry={capGeo} material={capMats()} castShadow receiveShadow />
    {/* crista */}
    <mesh position={[0, 0.72, 0]} castShadow>
      <boxGeometry args={[0.16, 0.14, 1.3]} />
      <meshStandardMaterial color="#5b5d62" metalness={0.7} roughness={0.4} />
    </mesh>
    {/* olhos brancos lá dentro da fenda */}
    {olhos > 0.01 &&
      [-1, 1].map((s) => (
        <mesh key={s} position={[s * 0.22, -0.02, 0.732]} material={olhoMat()} scale={[1, olhos, 1]}>
          <planeGeometry args={[0.2, 0.09]} />
        </mesh>
      ))}
  </group>
);

// ---------- lenço azul ----------
function lencoTex() {
  return canvasTex("lenco", 256, 256, (ctx, w, h) => {
    ctx.fillStyle = "#2f6fc4";
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 61, 0.08);
    ctx.strokeStyle = "#9cc4ff";
    ctx.lineWidth = 6;
    for (let y = 30; y < h; y += 64) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(w, y);
      ctx.stroke();
    }
    ctx.fillStyle = "#e9f1ff";
    for (let x = 16; x < w; x += 32)
      for (let y = 46; y < h; y += 64) {
        ctx.beginPath();
        ctx.arc(x, y + 8, 4, 0, 7);
        ctx.fill();
      }
  });
}
let _lenco: THREE.MeshStandardMaterial | null = null;
const lencoMat = () => (_lenco ??= new THREE.MeshStandardMaterial({ map: lencoTex(), roughness: 0.75 }));
// em coordenadas do tronco (cintura = 0, pescoço = 2)
export const Lenco: React.FC = () => (
  <group>
    <mesh position={[0, 1.88, 0]} material={lencoMat()} castShadow>
      <boxGeometry args={[2.12, 0.42, 1.14]} />
    </mesh>
    <mesh position={[0.42, 1.62, 0.6]} rotation={[0, 0, 0.4]} material={lencoMat()} castShadow>
      <boxGeometry args={[0.3, 0.3, 0.16]} />
    </mesh>
    <mesh position={[0.5, 1.12, 0.6]} rotation={[0.05, 0, 0.18]} material={lencoMat()} castShadow>
      <boxGeometry args={[0.3, 0.95, 0.08]} />
    </mesh>
    <mesh position={[0.72, 1.2, 0.58]} rotation={[0.05, 0, -0.12]} material={lencoMat()} castShadow>
      <boxGeometry args={[0.26, 0.8, 0.08]} />
    </mesh>
  </group>
);

// ---------- avental ----------
function aventalPaint(base: string, dark: string, avental: string): Paint {
  return (ctx, w, h) => {
    tunicFront(base, dark, dark, true)(ctx, w, h);
    ctx.fillStyle = avental;
    ctx.fillRect(w * 0.2, h * 0.28, w * 0.6, h * 0.72);
    ctx.fillRect(w * 0.26, 0, w * 0.06, h * 0.3);
    ctx.fillRect(w * 0.68, 0, w * 0.06, h * 0.3);
    noise(ctx, w, h, 71, 0.05);
    pesponto(ctx, w * 0.22, h * 0.3, w * 0.78, h * 0.3, "rgba(0,0,0,0.25)", 2);
    ctx.strokeStyle = "rgba(0,0,0,0.2)";
    ctx.lineWidth = 3;
    ctx.strokeRect(w * 0.36, h * 0.58, w * 0.28, h * 0.18);
  };
}

// ---------- figurantes ----------
type Fig = {
  nome: string;
  camisa: string;
  escuro: string;
  calca: string;
  bota?: string;
  pele: string;
  cabelo: "esp" | "coque" | "velho" | "tranca" | "capacete" | "nenhum";
  corCabelo?: [string, string];
  avental?: string;
  barba?: [string, string];
  frente?: Paint;
  acessorio?: React.ReactNode;
  seed?: number;
  luva?: string;
};
function hairNode(f: Fig): ((pele: string) => React.ReactNode) | undefined {
  const c = f.corCabelo ?? ["#3a2416", "#7a4a2a"];
  const est = { base: c[0], ponta: c[1] };
  const seed = f.seed ?? 3;
  let g: THREE.BufferGeometry | null = null;
  if (f.cabelo === "esp") g = cabeloEspetado(seed, est);
  if (f.cabelo === "coque") g = cabeloCoque(seed, est);
  if (f.cabelo === "velho") g = cabeloVelho(seed, est);
  if (f.cabelo === "tranca") g = cabeloTranca(seed, est);
  const b = f.barba ? barba(seed + 1, { base: f.barba[0], ponta: f.barba[1] }) : null;
  if (f.cabelo === "capacete") {
    const tranca = f.corCabelo ? cabeloTranca(seed, est, false) : null;
    return () => (
      <group>
        <CapaceteOco />
        {tranca && <mesh geometry={tranca} material={matCabelo()} castShadow />}
      </group>
    );
  }
  if (!g && !b) return undefined;
  return () => (
    <group>
      {g && <mesh geometry={g} material={matCabelo()} castShadow receiveShadow />}
      {b && <mesh geometry={b} material={matCabelo()} castShadow receiveShadow />}
    </group>
  );
}
function figurante(f: Fig): Spec {
  const k = f.nome;
  const frente = mat(`${k}-tf`, f.frente ?? (f.avental ? aventalPaint(f.camisa, f.escuro, f.avental) : tunicFront(f.camisa, f.escuro, f.escuro)));
  const lado = mat(`${k}-ts`, tunicSide(f.camisa, f.escuro, f.escuro));
  const braco = mat(`${k}-arm`, sleeve(f.camisa, f.escuro, 0.2, f.luva ?? f.pele));
  const perna = mat(`${k}-leg`, pants(f.calca, f.bota ?? "#33241a", 0.28));
  return {
    nome: k,
    pele: f.pele,
    tronco: six(lado, solid(f.camisa), solid(f.escuro), frente, lado),
    braco: six(braco, solid(f.camisa), solid(f.luva ?? f.pele), braco, braco),
    perna: six(perna, solid(f.calca), solid("#2a1d14"), perna, perna),
    cabelo: hairNode(f),
    acessorioTronco: f.acessorio,
  };
}

// Lia: creme com detalhes caramelo, lenço azul, trança cor de mel
function liaFrente(): Paint {
  return (ctx, w, h) => {
    const base = "#ede0c2",
      dark = "#a7865a";
    ctx.fillStyle = base;
    ctx.fillRect(0, 0, w, h);
    noise(ctx, w, h, 81, 0.05);
    // corpete com cordão
    ctx.fillStyle = "#c49a62";
    ctx.fillRect(w * 0.3, h * 0.36, w * 0.4, h * 0.42);
    ctx.strokeStyle = "#ede0c2";
    ctx.lineWidth = 4;
    for (let y = h * 0.4; y < h * 0.76; y += 26) {
      ctx.beginPath();
      ctx.moveTo(w * 0.44, y);
      ctx.lineTo(w * 0.56, y + 13);
      ctx.moveTo(w * 0.56, y);
      ctx.lineTo(w * 0.44, y + 13);
      ctx.stroke();
    }
    pesponto(ctx, w * 0.3, h * 0.36, w * 0.3, h * 0.78, dark, 2);
    pesponto(ctx, w * 0.7, h * 0.36, w * 0.7, h * 0.78, dark, 2);
    faixaBordada(ctx, h * 0.86, w, h * 0.1, "#7b5a36", "#ede0c2");
  };
}

let _novo: Record<string, Spec> | null = null;
export function elencoFilme(): Record<string, Spec> {
  if (_novo) return _novo;
  const base = elenco();
  const liaCor: [string, string] = ["#8e4c22", "#e3a15a"];
  const lia = figurante({ nome: "lia", camisa: "#ede0c2", escuro: "#a7865a", calca: "#8a6a4a", bota: "#4a3222", pele: "#efc29a", cabelo: "tranca", corCabelo: liaCor, frente: liaFrente(), acessorio: <Lenco />, seed: 21 });
  const liaCap = { ...lia, nome: "liaCap", cabelo: hairNode({ nome: "x", camisa: "", escuro: "", calca: "", pele: "", cabelo: "capacete", corCabelo: liaCor, seed: 21 }) };
  const tiaoSem: Spec = { ...base.tiao, nome: "tiaoSem", cabelo: hairNode({ nome: "x", camisa: "", escuro: "", calca: "", pele: "", cabelo: "esp", corCabelo: ["#1e140e", "#4a3020"], seed: 31 }) };
  const padeiro = figurante({ nome: "padeiro", camisa: "#e9e2d2", escuro: "#b8ad96", calca: "#6a5a48", pele: "#e0a878", cabelo: "esp", corCabelo: ["#2b1a10", "#5a3a20"], avental: "#fbf8f0", seed: 41, barba: ["#2b1a10", "#4a2e1a"] });
  const padeiroOco = { ...padeiro, nome: "padeiroOco", cabelo: hairNode({ nome: "x", camisa: "", escuro: "", calca: "", pele: "", cabelo: "capacete" }) };
  const costureira = figurante({
    nome: "costureira",
    camisa: "#8a5a9c",
    escuro: "#5c3a6a",
    calca: "#5c3a6a",
    pele: "#c78456",
    cabelo: "coque",
    corCabelo: ["#1b1b1b", "#4a4040"],
    seed: 51,
    acessorio: (
      <mesh position={[0.45, 1.3, 0.53]} rotation={[0, 0, 0.1]}>
        <boxGeometry args={[0.16, 1.4, 0.04]} />
        <meshStandardMaterial color="#f2c14e" />
      </mesh>
    ),
  });
  const paiTiao = figurante({ nome: "paiTiao", camisa: "#6c8838", escuro: "#4a5e26", calca: "#56708e", pele: "#d99a68", cabelo: "esp", corCabelo: ["#1e140e", "#3a281a"], seed: 61, barba: ["#1e140e", "#3a281a"] });
  const oco = figurante({ nome: "oco", camisa: "#7a7064", escuro: "#4e463e", calca: "#4a4038", pele: "#c9a07a", cabelo: "capacete" });
  const guardLuva: Spec = { ...base.guardiao, nome: "guardLuva", braco: six(mat("gd-arm-luva", sleeve("#4a4e5a", "#353843", 0.2, "#2b1d14")), solid("#4a4e5a"), solid("#2b1d14"), mat("gd-arm-luva", sleeve("#4a4e5a", "#353843", 0.2, "#2b1d14")), mat("gd-arm-luva", sleeve("#4a4e5a", "#353843", 0.2, "#2b1d14"))) };
  _novo = { ...base, lia, liaCap, tiaoSem, padeiro, padeiroOco, costureira, paiTiao, oco, guardLuva };
  return _novo;
}

// chapéu do Tião solto (coordenadas da cabeça; use dentro de um grupo com escala 0,3)
export const ChapeuTiao: React.FC = () => <>{strawHat()}</>;

// ---------- objetos de cena (metros) ----------
const madeira = () => new THREE.MeshStandardMaterial({ map: plankTex([1, 1], 30), roughness: 0.85 });
export const Carrinho: React.FC<{ roda?: number }> = ({ roda = 0 }) => {
  const m = useMemo(() => ({ mad: madeira(), ferro: new THREE.MeshStandardMaterial({ color: "#3a3532", metalness: 0.5, roughness: 0.5 }), pneu: new THREE.MeshStandardMaterial({ color: "#2a2420", roughness: 0.9 }) }), []);
  // frente = +z; a caçamba fica entre z -0.5 e 0.5
  return (
    <group>
      <mesh position={[0, 0.48, 0]} material={m.mad} castShadow receiveShadow>
        <boxGeometry args={[0.8, 0.07, 1.0]} />
      </mesh>
      {[-1, 1].map((s) => (
        <mesh key={s} position={[s * 0.43, 0.65, 0]} rotation={[0, 0, s * 0.25]} material={m.mad} castShadow>
          <boxGeometry args={[0.06, 0.38, 1.05]} />
        </mesh>
      ))}
      <mesh position={[0, 0.65, 0.53]} rotation={[-0.35, 0, 0]} material={m.mad} castShadow>
        <boxGeometry args={[0.95, 0.38, 0.06]} />
      </mesh>
      <mesh position={[0, 0.63, -0.5]} material={m.mad} castShadow>
        <boxGeometry args={[0.9, 0.32, 0.06]} />
      </mesh>
      {/* cabos */}
      {[-1, 1].map((s) => (
        <group key={`c${s}`}>
          <mesh position={[s * 0.32, 0.5, -0.35]} rotation={[0.1, 0, 0]} material={m.mad} castShadow>
            <boxGeometry args={[0.07, 0.07, 1.9]} />
          </mesh>
          <mesh position={[s * 0.3, 0.22, -0.32]} material={m.ferro}>
            <boxGeometry args={[0.05, 0.45, 0.05]} />
          </mesh>
        </group>
      ))}
      {/* roda */}
      <group position={[0, 0.24, 0.62]} rotation={[roda, 0, 0]}>
        <mesh rotation={[0, 0, Math.PI / 2]} material={m.pneu} castShadow>
          <cylinderGeometry args={[0.24, 0.24, 0.1, 18]} />
        </mesh>
        <mesh rotation={[0, 0, Math.PI / 2]} material={m.ferro}>
          <boxGeometry args={[0.11, 0.42, 0.05]} />
        </mesh>
      </group>
    </group>
  );
};

const chama = new THREE.MeshStandardMaterial({ color: "#ffd59a", emissive: new THREE.Color("#ffa24a"), emissiveIntensity: 5 });
const ferroLamp = new THREE.MeshStandardMaterial({ color: "#2b2420", roughness: 0.5, metalness: 0.6 });
// lampião de mão (metros); origem = alça
export const LampiaoMao: React.FC<{ luz?: number; tremor?: number }> = ({ luz = 1, tremor = 0 }) => (
  <group>
    <mesh position={[0, 0.02, 0]} material={ferroLamp}>
      <torusGeometry args={[0.05, 0.008, 6, 12, Math.PI]} />
    </mesh>
    <mesh position={[0, -0.04, 0]} material={ferroLamp}>
      <coneGeometry args={[0.09, 0.07, 4]} />
    </mesh>
    <mesh position={[0, -0.15, 0]} material={chama}>
      <boxGeometry args={[0.1, 0.14, 0.1]} />
    </mesh>
    <mesh position={[0, -0.25, 0]} material={ferroLamp}>
      <boxGeometry args={[0.14, 0.04, 0.14]} />
    </mesh>
    {luz > 0 && <pointLight position={[0, -0.15, 0.05]} color="#ffa04c" intensity={luz * (6 + tremor)} distance={9} decay={2} castShadow={false} />}
  </group>
);

// cristais azuis (metros)
const cristalMat = new THREE.MeshStandardMaterial({ color: "#8fe6ff", emissive: new THREE.Color("#2fb8ff"), emissiveIntensity: 2.2, roughness: 0.2, metalness: 0.1 });
export const Cristais: React.FC<{ n?: number; seed?: number; raio?: number; alto?: number }> = ({ n = 7, seed = 1, raio = 0.3, alto = 0.5 }) => {
  const cs = useMemo(() => {
    const r = rng(seed);
    return Array.from({ length: n }, () => ({ x: (r() - 0.5) * raio * 2, z: (r() - 0.5) * raio * 2, h: alto * (0.5 + r()), rx: (r() - 0.5) * 0.7, rz: (r() - 0.5) * 0.7 }));
  }, [n, seed, raio, alto]);
  return (
    <group>
      {cs.map((c, i) => (
        <mesh key={i} position={[c.x, c.h * 0.4, c.z]} rotation={[c.rx, i, c.rz]} scale={[c.h * 0.32, c.h, c.h * 0.32]} material={cristalMat} castShadow>
          <octahedronGeometry args={[0.5, 0]} />
        </mesh>
      ))}
    </group>
  );
};

// ---------- multidão instanciada: Ocos (capacete) que viram gente ----------
export type PessoaPovo = { shirt: THREE.Color; pants: THREE.Color; skin: THREE.Color; hair: THREE.Color; tipo: number; s: number; ph: number };
export type EstadoPovo = {
  x: number;
  y: number;
  z: number;
  rot: number;
  passo?: number; // fase da caminhada (rad); undefined = parado
  carrega?: boolean; // balde de cristal na frente
  empurra?: number; // braços para a frente (alavanca)
  inclina?: number;
  queda?: number; // segundos desde que o capacete caiu (<0 = ainda com capacete)
  rosto?: number; // 0 vazio, 1 piscando, 2 susto, 3 feliz
  bracosCima?: number;
  some?: boolean;
};
const SH = ["#7a5a4a", "#6c7a5a", "#5a6a7a", "#7a6a50", "#6a5a72", "#8a7a62", "#5a4a42", "#4f6668", "#8a6a48"];
const SHV = ["#b8574a", "#d9a441", "#4f7fa8", "#6c9a52", "#8a5a9c", "#d0c3a4", "#9b4436", "#3f6b72", "#c97f3a"];
const SK = ["#e7b07a", "#d99a68", "#c78456", "#f0c393", "#a8693f"];
const HR = ["#2b1a10", "#4a2a16", "#6b3a1f", "#1b1b1b", "#a36a2c", "#d9c08a"];
export function gerarPovo(n: number, seed: number, cores = false): PessoaPovo[] {
  const r = rng(seed);
  return Array.from({ length: n }, () => ({
    shirt: new THREE.Color((cores ? SHV : SH)[Math.floor(r() * SH.length)]),
    pants: new THREE.Color(["#4b3a2a", "#3d4a5c", "#5b4632", "#2f3a2f"][Math.floor(r() * 4)]),
    skin: new THREE.Color(SK[Math.floor(r() * SK.length)]),
    hair: new THREE.Color(HR[Math.floor(r() * HR.length)]),
    tipo: [0, 1, 0, 2, 1, 0][Math.floor(r() * 6)],
    s: 0.92 + r() * 0.16,
    ph: r() * 6.28,
  }));
}
const ROSTOS: Expr[] = [
  { olhos: "semi", boca: "reta", sob: "nenhuma" },
  { olhos: "fechado", boca: "reta", sob: "normal" },
  { olhos: "bolinha", boca: "o", sob: "alta" },
  { olhos: "feliz", boca: "aberta", sob: "alta" },
];
const Z0 = new THREE.Matrix4().makeScale(0, 0, 0);
export const Povo: React.FC<{ pessoas: PessoaPovo[]; t: number; estado: (i: number, t: number, p: PessoaPovo) => EstadoPovo; sombra?: boolean }> = ({ pessoas, t, estado, sombra = true }) => {
  const N = pessoas.length;
  const parts = useMemo(() => {
    const g = (w: number, h: number, d: number) => new RoundedBoxGeometry(w, h, d, 2, 0.06);
    const m = () => new THREE.MeshStandardMaterial({ roughness: 0.8 });
    const im = (geo: THREE.BufferGeometry, mt: THREE.Material | THREE.Material[]) => new THREE.InstancedMesh(geo, mt, N);
    const o: Record<string, THREE.InstancedMesh> = {
      legL: im(g(0.98, 2, 1), m()),
      legR: im(g(0.98, 2, 1), m()),
      torso: im(g(2, 2, 1), m()),
      armL: im(g(0.98, 2, 0.98), m()),
      armR: im(g(0.98, 2, 0.98), m()),
      head: im(g(1.25, 1.2, 1.25), m()),
      cap: im(capGeo, capMats()),
      olhoL: im(new THREE.PlaneGeometry(0.2, 0.09), olhoMat()),
      olhoR: im(new THREE.PlaneGeometry(0.2, 0.09), olhoMat()),
      balde: im(new THREE.CylinderGeometry(0.55, 0.45, 0.8, 12), new THREE.MeshStandardMaterial({ map: plankTex([2, 1], 30), roughness: 0.85 })),
      cristal: im(new THREE.OctahedronGeometry(0.5, 0), cristalMat),
    };
    for (let k = 0; k < 3; k++) o[`hair${k}`] = im(cabeloMultidao(k, 30 + k), new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6, side: THREE.DoubleSide }));
    ROSTOS.forEach((e, k) => {
      o[`face${k}`] = im(new THREE.PlaneGeometry(1.16, 1.12), new THREE.MeshStandardMaterial({ map: faceTex(e), transparent: true, roughness: 0.6, polygonOffset: true, polygonOffsetFactor: -2 }));
    });
    Object.values(o).forEach((x) => {
      x.castShadow = sombra;
      x.receiveShadow = true;
      x.frustumCulled = false;
    });
    o.olhoL.castShadow = o.olhoR.castShadow = false;
    return o;
  }, [N, sombra]);
  useLayoutEffect(() => {
    const M = new THREE.Matrix4(),
      T = new THREE.Matrix4(),
      R = new THREE.Matrix4(),
      P = new THREE.Matrix4(),
      base = new THREE.Matrix4();
    const q = new THREE.Quaternion(),
      Y = new THREE.Vector3(0, 1, 0);
    pessoas.forEach((p, i) => {
      const e = estado(i, t, p);
      if (e.some) {
        Object.values(parts).forEach((im) => im.setMatrixAt(i, Z0));
        return;
      }
      q.setFromAxisAngle(Y, e.rot);
      const passo = e.passo;
      const sw = passo === undefined ? 0 : Math.sin(passo) * 0.55;
      const bob = passo === undefined ? 0 : Math.abs(Math.cos(passo)) * 0.12;
      base.compose(new THREE.Vector3(e.x, e.y, e.z), q, new THREE.Vector3(0.3 * p.s, 0.3 * p.s, 0.3 * p.s));
      const lean = e.inclina ?? 0;
      const put = (im: THREE.InstancedMesh, x: number, y: number, z: number, rx = 0, pivotY = 0, rz = 0) => {
        T.makeTranslation(x, y + bob, z);
        R.makeRotationFromEuler(new THREE.Euler(rx, 0, rz));
        P.makeTranslation(0, -pivotY, 0);
        M.copy(base).multiply(T).multiply(R).multiply(P);
        im.setMatrixAt(i, M);
      };
      // tronco inclinado: tudo acima da cintura gira em torno de y=2
      const upper = (im: THREE.InstancedMesh, x: number, y: number, z: number, rx = 0, pivotY = 0, rz = 0) => {
        T.makeTranslation(0, 2 + bob, 0);
        R.makeRotationX(lean);
        const T2 = new THREE.Matrix4().makeTranslation(x, y - 2, z);
        const R2 = new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(rx, 0, rz));
        P.makeTranslation(0, -pivotY, 0);
        M.copy(base).multiply(T).multiply(R).multiply(T2).multiply(R2).multiply(P);
        im.setMatrixAt(i, M);
      };
      put(parts.legL, -0.5, 2, 0, sw, 1);
      put(parts.legR, 0.5, 2, 0, -sw, 1);
      upper(parts.torso, 0, 3, 0);
      const carrega = e.carrega;
      const emp = e.empurra ?? 0;
      const cima = e.bracosCima ?? 0;
      const aL = carrega ? -1.15 : emp ? -1.4 * emp : cima ? -2.8 * cima + Math.sin(t * 9 + p.ph) * 0.2 : -sw * 0.8;
      const aR = carrega ? -1.15 : emp ? -1.4 * emp : cima ? -2.6 * cima + Math.sin(t * 9 + p.ph + 1) * 0.2 : sw * 0.8;
      upper(parts.armL, -1.5, 3.9, 0, aL, 0.9);
      upper(parts.armR, 1.5, 3.9, 0, aR, 0.9);
      upper(parts.head, 0, 4.66, 0);
      // capacete
      const qd = e.queda ?? -1;
      let olhos = 1;
      if (qd < 0) {
        upper(parts.cap, 0, 4.72, 0);
      } else {
        olhos = 0;
        const u = Math.min(1, qd / 0.85);
        const side = i % 2 ? 1 : -1;
        const lift = Math.min(1, qd / 0.15);
        const fall = Math.max(0, u);
        const yy = 4.72 + lift * 0.6 - 0.6 * 0 + (fall > 0.15 ? -Math.pow((fall - 0.15) / 0.85, 2) * 4.0 : 0);
        const bounce = qd > 0.85 ? Math.abs(Math.sin((qd - 0.85) * 9)) * Math.exp(-(qd - 0.85) * 5) * 0.5 : 0;
        put(parts.cap, side * fall * 1.7, Math.max(0.72, yy) + bounce, fall * 0.9, fall * 1.6 * side, 0, side * fall * 1.2);
      }
      if (olhos > 0) {
        upper(parts.olhoL, -0.22, 4.72 - 0.02, 0.733);
        upper(parts.olhoR, 0.22, 4.72 - 0.02, 0.733);
      } else {
        parts.olhoL.setMatrixAt(i, Z0);
        parts.olhoR.setMatrixAt(i, Z0);
      }
      // cabelo e rosto só aparecem sem capacete
      for (let k = 0; k < 3; k++) {
        if (qd >= 0 && k === p.tipo) upper(parts[`hair${k}`], 0, 4.66, 0);
        else parts[`hair${k}`].setMatrixAt(i, Z0);
        parts[`hair${k}`].setColorAt(i, p.hair);
      }
      const rosto = e.rosto ?? 0;
      for (let k = 0; k < ROSTOS.length; k++) {
        if (qd >= 0 && k === rosto) upper(parts[`face${k}`], 0, 4.66, 0.628);
        else parts[`face${k}`].setMatrixAt(i, Z0);
      }
      if (carrega) {
        upper(parts.balde, 0, 2.7, 1.55);
        upper(parts.cristal, 0, 3.25, 1.55, 0.3, 0, 0.4);
      } else {
        parts.balde.setMatrixAt(i, Z0);
        parts.cristal.setMatrixAt(i, Z0);
      }
      parts.legL.setColorAt(i, p.pants);
      parts.legR.setColorAt(i, p.pants);
      parts.torso.setColorAt(i, p.shirt);
      parts.armL.setColorAt(i, p.shirt);
      parts.armR.setColorAt(i, p.shirt);
      parts.head.setColorAt(i, p.skin);
    });
    Object.values(parts).forEach((im) => {
      im.instanceMatrix.needsUpdate = true;
      if (im.instanceColor) im.instanceColor.needsUpdate = true;
    });
  }, [t, parts, pessoas, estado]);
  return (
    <group>
      {Object.entries(parts).map(([k, im]) => (
        <primitive key={k} object={im} />
      ))}
    </group>
  );
};

export const _sp: Spec | null = null;
