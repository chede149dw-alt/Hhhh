// Cenários de rua do filme 3: a orla da praia (calçadão, areia, mar, prédios) e o centro (avenida, banco, noite de chuva).
import * as THREE from "three";
import React, { useMemo } from "react";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { canvasTex, waterNormalTex } from "../bussola/lib/tex";
import { rng, V3 } from "../bussola/lib/util";
import { PRESETS, Pal, Preset } from "../bussola/lib/presets";
import { Ceu, Ambiente, Nuvens } from "../bussola/Mundo";
import { Sol } from "../sombras/vila";

// ---------------- texturas ----------------
const tCalcadao = () =>
  canvasTex(
    "h-calcadao",
    512,
    512,
    (ctx, w, h) => {
      ctx.fillStyle = "#f1ede4";
      ctx.fillRect(0, 0, w, h);
      ctx.fillStyle = "#2b2b2e";
      // ondas largas (padrão de calçadão), sem emenda: 2 períodos na largura
      for (let y0 = -h * 0.25; y0 < h * 1.25; y0 += h / 2) {
        ctx.beginPath();
        for (let x = 0; x <= w; x += 4) ctx.lineTo(x, y0 + Math.sin((x / w) * Math.PI * 4) * h * 0.1);
        for (let x = w; x >= 0; x -= 4) ctx.lineTo(x, y0 + h * 0.22 + Math.sin((x / w) * Math.PI * 4) * h * 0.1);
        ctx.closePath();
        ctx.fill();
      }
      const r = rng(31);
      for (let i = 0; i < 2600; i++) {
        ctx.fillStyle = `rgba(${r() > 0.5 ? 255 : 0},${r() > 0.5 ? 255 : 0},${r() > 0.5 ? 255 : 0},${0.06 * r()})`;
        ctx.fillRect(r() * w, r() * h, 3 + r() * 5, 3 + r() * 5);
      }
    },
    { repeat: [1, 1] }
  );
const tAreia = () =>
  canvasTex(
    "h-areia",
    512,
    512,
    (ctx, w, h) => {
      ctx.fillStyle = "#ead7a6";
      ctx.fillRect(0, 0, w, h);
      const r = rng(32);
      for (let i = 0; i < 9000; i++) {
        const v = r();
        ctx.fillStyle = v > 0.5 ? `rgba(255,248,225,${0.25 * r()})` : `rgba(160,120,70,${0.18 * r()})`;
        ctx.fillRect(r() * w, r() * h, 1 + r() * 2.5, 1 + r() * 2.5);
      }
      // marcas de pegadas e ondulações suaves
      ctx.strokeStyle = "rgba(170,130,80,0.08)";
      ctx.lineWidth = 6;
      for (let i = 0; i < 12; i++) {
        ctx.beginPath();
        const y = r() * h;
        for (let x = 0; x <= w; x += 8) ctx.lineTo(x, y + Math.sin(x * 0.03 + i) * 6);
        ctx.stroke();
      }
    },
    { repeat: [1, 1] }
  );
const tAsfalto = (molhado = false) =>
  canvasTex(
    `h-asfalto${molhado ? "m" : ""}`,
    512,
    512,
    (ctx, w, h) => {
      ctx.fillStyle = molhado ? "#2c2e36" : "#4a4c52";
      ctx.fillRect(0, 0, w, h);
      const r = rng(33);
      for (let i = 0; i < 7000; i++) {
        const v = r() > 0.5 ? 255 : 0;
        ctx.fillStyle = `rgba(${v},${v},${v},${0.07 * r()})`;
        ctx.fillRect(r() * w, r() * h, 1 + r() * 3, 1 + r() * 3);
      }
      // faixa tracejada no meio (a textura cobre 1 faixa de 8 m)
      ctx.fillStyle = "#e9e4d2";
      ctx.fillRect(w * 0.49, 0, w * 0.02, h * 0.5);
    },
    { repeat: [1, 1] }
  );
type Fachada = { base: string; vidro: string; varanda?: string; cols: number; andares: number; seed: number; noite?: boolean };
const tFachada = (k: string, F: Fachada) =>
  canvasTex(`h-fach-${k}-${F.noite ? "n" : "d"}`, 256, 256, (ctx, w, h) => {
    const r = rng(F.seed);
    ctx.fillStyle = F.base;
    ctx.fillRect(0, 0, w, h);
    const cw = w / F.cols,
      ch = h / F.andares;
    for (let a = 0; a < F.andares; a++)
      for (let c = 0; c < F.cols; c++) {
        const x = c * cw,
          y = a * ch;
        const aceso = F.noite && r() > 0.45;
        ctx.fillStyle = aceso ? ["#ffd98a", "#ffe7b0", "#bfe2ff"][Math.floor(r() * 3)] : F.vidro;
        ctx.fillRect(x + cw * 0.14, y + ch * 0.16, cw * 0.72, ch * 0.6);
        if (!aceso) {
          ctx.fillStyle = "rgba(255,255,255,0.22)";
          ctx.beginPath();
          ctx.moveTo(x + cw * 0.14, y + ch * 0.16);
          ctx.lineTo(x + cw * 0.4, y + ch * 0.16);
          ctx.lineTo(x + cw * 0.14, y + ch * 0.6);
          ctx.fill();
        }
        if (F.varanda) {
          ctx.fillStyle = F.varanda;
          ctx.fillRect(x + cw * 0.06, y + ch * 0.74, cw * 0.88, ch * 0.12);
          ctx.fillStyle = "rgba(0,0,0,0.18)";
          ctx.fillRect(x + cw * 0.06, y + ch * 0.86, cw * 0.88, ch * 0.04);
        }
      }
  });
const tVidro = (k: string, cor: string, noite = false, seed = 1) =>
  canvasTex(`h-vidro-${k}-${noite ? "n" : "d"}`, 256, 512, (ctx, w, h) => {
    const g = ctx.createLinearGradient(0, 0, w, h);
    g.addColorStop(0, cor);
    g.addColorStop(0.5, "#ffffff");
    g.addColorStop(1, cor);
    ctx.fillStyle = cor;
    ctx.fillRect(0, 0, w, h);
    ctx.globalAlpha = noite ? 0.05 : 0.35;
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
    ctx.globalAlpha = 1;
    const r = rng(seed);
    if (noite)
      for (let y = 0; y < 16; y++)
        for (let x = 0; x < 6; x++) {
          if (r() > 0.5) continue;
          ctx.fillStyle = ["#ffe2a0", "#cfe8ff", "#fff1c8"][Math.floor(r() * 3)];
          ctx.fillRect((x * w) / 6 + 2, (y * h) / 16 + 3, w / 6 - 4, h / 16 - 6);
        }
    ctx.strokeStyle = noite ? "#0d1220" : "rgba(30,40,60,0.55)";
    ctx.lineWidth = 3;
    for (let x = 0; x <= 6; x++) {
      ctx.beginPath();
      ctx.moveTo((x * w) / 6, 0);
      ctx.lineTo((x * w) / 6, h);
      ctx.stroke();
    }
    for (let y = 0; y <= 16; y++) {
      ctx.beginPath();
      ctx.moveTo(0, (y * h) / 16);
      ctx.lineTo(w, (y * h) / 16);
      ctx.stroke();
    }
  });
const tTexto = (k: string, txt: string, fundo: string, cor: string, w = 512, h = 128, fonte = 0.62) =>
  canvasTex(`h-txt-${k}`, w, h, (ctx) => {
    ctx.fillStyle = fundo;
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = cor;
    ctx.font = `900 ${h * fonte}px sans-serif`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(txt, w / 2, h * 0.54);
  });

// ---------------- objetos de rua ----------------
const geoCache = new Map<string, THREE.BufferGeometry>();
const rb = (w: number, h: number, d: number, r: number) => {
  const k = `${w},${h},${d},${r}`;
  if (!geoCache.has(k)) geoCache.set(k, new RoundedBoxGeometry(w, h, d, 3, r));
  return geoCache.get(k)!;
};
const matCache = new Map<string, THREE.MeshStandardMaterial>();
export const M = (cor: string, rough = 0.6, metal = 0, emis?: string, ei = 1) => {
  const k = `${cor}|${rough}|${metal}|${emis}|${ei}`;
  if (!matCache.has(k)) matCache.set(k, new THREE.MeshStandardMaterial({ color: cor, roughness: rough, metalness: metal, emissive: new THREE.Color(emis ?? "#000000"), emissiveIntensity: emis ? ei : 0 }));
  return matCache.get(k)!;
};
const vidroCarro = () => M("#26384a", 0.08, 0.6);
const pneu = () => M("#1c1c1f", 0.8);
const calota = () => M("#c8ccd2", 0.3, 0.8);

// carro compacto arredondado (frente para +x); comprimento ~4 m
export const Carro: React.FC<{ cor: string; giroRoda?: number; farol?: number }> = ({ cor, giroRoda = 0, farol = 0 }) => (
  <group>
    <mesh position={[0, 0.62, 0]} geometry={rb(4, 0.75, 1.8, 0.3)} material={M(cor, 0.25, 0.3)} castShadow receiveShadow />
    <mesh position={[-0.25, 1.22, 0]} geometry={rb(2.2, 0.7, 1.6, 0.3)} material={M(cor, 0.25, 0.3)} castShadow />
    <mesh position={[-0.25, 1.24, 0]} geometry={rb(2.25, 0.5, 1.64, 0.2)} material={vidroCarro()} />
    {[
      [1.25, 0.9],
      [-1.25, 0.9],
      [1.25, -0.9],
      [-1.25, -0.9],
    ].map(([x, z], i) => (
      <group key={i} position={[x, 0.38, z]} rotation={[Math.PI / 2, 0, 0]}>
        <group rotation={[0, giroRoda, 0]}>
          <mesh material={pneu()} castShadow>
            <cylinderGeometry args={[0.38, 0.38, 0.28, 18]} />
          </mesh>
          <mesh position={[0, z > 0 ? 0.15 : -0.15, 0]} material={calota()}>
            <cylinderGeometry args={[0.2, 0.2, 0.02, 12]} />
          </mesh>
        </group>
      </group>
    ))}
    {[-0.6, 0.6].map((z) => (
      <mesh key={z} position={[2.0, 0.72, z]} material={M("#fff6dc", 0.2, 0, "#fff3d0", 0.3 + farol * 4)}>
        <boxGeometry args={[0.06, 0.18, 0.4]} />
      </mesh>
    ))}
    {[-0.6, 0.6].map((z) => (
      <mesh key={`t${z}`} position={[-2.0, 0.72, z]} material={M("#c8201a", 0.3, 0, "#ff2a1a", 0.4 + farol * 2)}>
        <boxGeometry args={[0.06, 0.16, 0.36]} />
      </mesh>
    ))}
  </group>
);
// carro-forte do banco (frente para +x), ~6 m
export const CarroForte: React.FC<{ giroRoda?: number }> = ({ giroRoda = 0 }) => {
  const placa = useMemo(() => new THREE.MeshStandardMaterial({ map: tTexto("forte", "FORTE", "#2f4a6e", "#ffd23a", 512, 128, 0.7), roughness: 0.5 }), []);
  return (
    <group>
      <mesh position={[-0.6, 1.55, 0]} geometry={rb(4.6, 2.4, 2.3, 0.18)} material={M("#4a6a8e", 0.4, 0.5)} castShadow receiveShadow />
      <mesh position={[2.05, 1.05, 0]} geometry={rb(1.7, 1.4, 2.2, 0.2)} material={M("#4a6a8e", 0.4, 0.5)} castShadow />
      <mesh position={[2.3, 1.45, 0]} geometry={rb(1.25, 0.7, 2.24, 0.12)} material={vidroCarro()} />
      {[-1, 1].map((s) => (
        <mesh key={s} position={[-0.6, 1.75, s * 1.16]} rotation={[0, s > 0 ? 0 : Math.PI, 0]} material={placa}>
          <planeGeometry args={[3.2, 0.8]} />
        </mesh>
      ))}
      <mesh position={[-2.92, 1.55, 0]} rotation={[0, -Math.PI / 2, 0]} material={M("#3a5576", 0.4, 0.5)}>
        <planeGeometry args={[1.9, 2.0]} />
      </mesh>
      {[
        [2.0, 1.05],
        [-2.0, 1.05],
        [2.0, -1.05],
        [-2.0, -1.05],
        [-0.9, 1.05],
        [-0.9, -1.05],
      ].map(([x, z], i) => (
        <group key={i} position={[x, 0.5, z]} rotation={[Math.PI / 2, 0, 0]}>
          <group rotation={[0, giroRoda, 0]}>
            <mesh material={pneu()} castShadow>
              <cylinderGeometry args={[0.5, 0.5, 0.36, 18]} />
            </mesh>
          </group>
        </group>
      ))}
      <mesh position={[0.2, 0.3, 0]} material={M("#2a2a30", 0.7)}>
        <boxGeometry args={[5.6, 0.3, 1.9]} />
      </mesh>
    </group>
  );
};
export const CORES_CARRO = ["#e8433a", "#2f7fd8", "#f2c12e", "#f4f2ec", "#3fae7a", "#ff8a3a", "#7a4ad8", "#20242c"];

// coqueiro (folhas em lâminas curvas)
let _coq: { tronco: THREE.BufferGeometry; folhas: THREE.BufferGeometry } | null = null;
function geoCoqueiro() {
  if (_coq) return _coq;
  const pts: THREE.Vector3[] = [];
  for (let i = 0; i <= 10; i++) {
    const t = i / 10;
    pts.push(new THREE.Vector3(Math.sin(t * 1.6) * 0.9 * t, t * 8, 0));
  }
  const curva = new THREE.CatmullRomCurve3(pts);
  const tronco = new THREE.TubeGeometry(curva, 20, 0.22, 8, false);
  const fs: THREE.BufferGeometry[] = [];
  const topo = pts[pts.length - 1];
  for (let k = 0; k < 9; k++) {
    const a = (k / 9) * Math.PI * 2;
    const seg = 10;
    const pos: number[] = [];
    const idx: number[] = [];
    for (let i = 0; i <= seg; i++) {
      const t = i / seg;
      const L = 3.6 * t;
      const cx = topo.x + Math.cos(a) * L,
        cz = topo.z + Math.sin(a) * L,
        cy = topo.y + 0.6 * t - 2.0 * t * t;
      const larg = 0.55 * Math.sin(Math.PI * Math.min(1, t * 1.15)) + 0.05;
      const nx = -Math.sin(a) * larg,
        nz = Math.cos(a) * larg;
      pos.push(cx - nx, cy - 0.12 * t, cz - nz, cx + nx, cy - 0.12 * t, cz + nz, cx, cy + 0.08, cz);
      if (i < seg) {
        const b = i * 3;
        idx.push(b, b + 3, b + 2, b + 2, b + 3, b + 5, b + 2, b + 5, b + 1, b + 1, b + 5, b + 4);
      }
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
    g.setIndex(idx);
    g.computeVertexNormals();
    fs.push(g.toNonIndexed());
  }
  for (let k = 0; k < 4; k++) {
    const c = new THREE.SphereGeometry(0.22, 8, 6);
    c.translate(topo.x + Math.cos(k * 1.7) * 0.25, topo.y - 0.25, topo.z + Math.sin(k * 1.7) * 0.25);
    fs.push(c.toNonIndexed());
  }
  _coq = { tronco, folhas: mergeGeometries(fs.map((g) => (g.deleteAttribute("uv"), g)))! };
  return _coq;
}
export const Coqueiro: React.FC<{ p: V3; r?: number; s?: number; vento?: number }> = ({ p, r = 0, s = 1, vento = 0 }) => {
  const g = geoCoqueiro();
  return (
    <group position={p} rotation={[0, r, vento * 0.06]} scale={s}>
      <mesh geometry={g.tronco} material={M("#9a7650", 0.9)} castShadow />
      <mesh geometry={g.folhas} castShadow>
        <meshStandardMaterial attach="material" color="#3e9a4a" roughness={0.7} side={THREE.DoubleSide} />
      </mesh>
    </group>
  );
};
// guarda-sol de praia (listrado) + cadeira
export const GuardaSol: React.FC<{ cor: [string, string]; abre?: number; inclina?: number; sem?: boolean }> = ({ cor, abre = 1, inclina = 0, sem }) => {
  const mat = useMemo(
    () =>
      new THREE.MeshStandardMaterial({
        side: THREE.DoubleSide,
        roughness: 0.7,
        map: canvasTex(`h-gs-${cor.join()}`, 256, 32, (ctx, w, h) => {
          for (let i = 0; i < 8; i++) {
            ctx.fillStyle = cor[i % 2];
            ctx.fillRect((i * w) / 8, 0, w / 8 + 1, h);
          }
        }),
      }),
    [cor]
  );
  return (
    <group rotation={[inclina, 0, inclina * 0.4]}>
      <mesh position={[0, 1.15, 0]} material={M("#f2f2ee", 0.4, 0.4)} castShadow>
        <cylinderGeometry args={[0.035, 0.035, 2.3, 6]} />
      </mesh>
      <mesh position={[0, 2.2, 0]} material={mat} castShadow scale={[1, abre, 1]}>
        <coneGeometry args={[1.3, 0.5, 16, 1, true]} />
      </mesh>
      {!sem && (
        <group position={[0.7, 0, 0.5]} rotation={[0, 0.5, 0]}>
          <mesh position={[0, 0.35, 0]} rotation={[-0.5, 0, 0]} material={M(cor[0], 0.7)} castShadow>
            <boxGeometry args={[0.6, 0.04, 0.9]} />
          </mesh>
        </group>
      )}
    </group>
  );
};
// quiosque de praia
const Quiosque: React.FC<{ cor: string; nome: string }> = ({ cor, nome }) => {
  const placa = useMemo(() => new THREE.MeshStandardMaterial({ map: tTexto(`q-${nome}`, nome, "#fffaf0", cor, 512, 128, 0.55), roughness: 0.6 }), [nome, cor]);
  return (
    <group>
      <mesh position={[0, 1.1, 0]} geometry={rb(3.2, 2.2, 2.4, 0.12)} material={M("#f6f2ea", 0.7)} castShadow receiveShadow />
      <mesh position={[0, 2.5, 0]} material={M(cor, 0.6)} castShadow>
        <coneGeometry args={[2.8, 0.9, 4, 1]} />
      </mesh>
      <mesh position={[0, 1.95, 1.22]} material={placa}>
        <planeGeometry args={[2.6, 0.55]} />
      </mesh>
      <mesh position={[0, 1.05, 1.25]} material={M("#7a5a3a", 0.7)}>
        <boxGeometry args={[3.0, 0.12, 0.4]} />
      </mesh>
    </group>
  );
};
// posto de salva-vidas
const PostoSalva: React.FC = () => (
  <group>
    {[
      [-0.8, -0.8],
      [0.8, -0.8],
      [-0.8, 0.8],
      [0.8, 0.8],
    ].map(([x, z], i) => (
      <mesh key={i} position={[x, 1.3, z]} material={M("#f4f2ec", 0.6)} castShadow>
        <boxGeometry args={[0.16, 2.6, 0.16]} />
      </mesh>
    ))}
    <mesh position={[0, 2.8, 0]} geometry={rb(2.2, 1.4, 2.2, 0.1)} material={M("#e0342a", 0.6)} castShadow />
    <mesh position={[0, 3.7, 0]} material={M("#f4f2ec", 0.6)} castShadow>
      <coneGeometry args={[1.8, 0.6, 4]} />
    </mesh>
    <mesh position={[0, 4.6, 0]} material={M("#f2f2ee", 0.4)}>
      <cylinderGeometry args={[0.03, 0.03, 1.4, 6]} />
    </mesh>
    <mesh position={[0.35, 5.1, 0]} material={M("#ffd23a", 0.6)}>
      <boxGeometry args={[0.7, 0.4, 0.02]} />
    </mesh>
  </group>
);

// ---------------- prédios ----------------
type Predio = { x: number; z: number; w: number; d: number; h: number; tipo: number; cor: string; vidro: string; varanda?: string; r?: number };
const CORES_PREDIO = ["#f4efe4", "#e9d8c2", "#cfe0ea", "#f2d3c4", "#e4e4dc", "#f6e7b8", "#d9e6d2"];
function gerarPredios(seed: number, x0: number, x1: number, z: number, hMin: number, hMax: number, face: 1 | -1): Predio[] {
  const r = rng(seed);
  const out: Predio[] = [];
  let x = x0;
  while (x < x1) {
    const w = 12 + r() * 10;
    out.push({ x: x + w / 2, z, w, d: 14 + r() * 6, h: hMin + r() * (hMax - hMin), tipo: Math.floor(r() * 3), cor: CORES_PREDIO[Math.floor(r() * CORES_PREDIO.length)], vidro: ["#3d5a78", "#2f4c66", "#46667f"][Math.floor(r() * 3)], varanda: r() > 0.4 ? "#ffffff" : undefined, r: face });
    x += w + 1 + r() * 2;
  }
  return out;
}
const Predios: React.FC<{ lista: Predio[]; noite?: boolean }> = ({ lista, noite = false }) => {
  const mats = useMemo(
    () =>
      lista.map((p, i) => {
        const cols = Math.max(3, Math.round(p.w / 3.2));
        const andares = Math.max(4, Math.round(p.h / 3));
        const t = tFachada(`${p.cor}${p.vidro}${p.varanda}${p.tipo}`, { base: p.cor, vidro: p.vidro, varanda: p.varanda, cols: 4, andares: 4, seed: i + 7, noite }).clone();
        t.wrapS = t.wrapT = THREE.RepeatWrapping;
        t.repeat.set(cols / 4, andares / 4);
        t.needsUpdate = true;
        const fr = new THREE.MeshStandardMaterial({ map: t, roughness: 0.7, emissive: new THREE.Color(noite ? "#ffffff" : "#000000"), emissiveMap: noite ? t : null, emissiveIntensity: noite ? 0.55 : 0 });
        const lado = new THREE.MeshStandardMaterial({ color: p.cor, roughness: 0.8 });
        const topo = new THREE.MeshStandardMaterial({ color: "#b9b4aa", roughness: 0.9 });
        return [lado, lado, topo, topo, fr, fr];
      }),
    [lista, noite]
  );
  return (
    <group>
      {lista.map((p, i) => (
        <group key={i} position={[p.x, 0, p.z]} rotation={[0, p.r === -1 ? Math.PI : 0, 0]}>
          <mesh position={[0, p.h / 2, -p.d / 2]} material={mats[i]} castShadow receiveShadow>
            <boxGeometry args={[p.w, p.h, p.d]} />
          </mesh>
          {/* térreo com toldo/loja */}
          <mesh position={[0, 1.6, 0.25]} material={M(["#e8433a", "#2f7fd8", "#3fae7a", "#ff8a3a"][i % 4], 0.6)} castShadow>
            <boxGeometry args={[p.w * 0.7, 0.12, 1.4]} />
          </mesh>
          <mesh position={[0, 1.1, 0.01]} material={M(noite ? "#ffe2a0" : "#3a4a5a", 0.2, 0.2, noite ? "#ffd98a" : undefined, 1.2)}>
            <planeGeometry args={[p.w * 0.66, 1.9]} />
          </mesh>
          {/* caixa d'água / casinha no topo */}
          <mesh position={[p.w * 0.2, p.h + 0.9, -p.d * 0.5]} material={M("#d8d4cc", 0.8)} castShadow>
            <boxGeometry args={[3, 1.8, 3]} />
          </mesh>
        </group>
      ))}
    </group>
  );
};

// ================= PRAIA =================
export const PRAIA = { mar: -19.5, areia0: -16, calcadao: [6, 14] as [number, number], rua: [14, 24] as [number, number], predios: 29 };
// as barracas na areia (também usadas no tornado)
export const BARRACAS_PRAIA: { p: V3; cor: [string, string] }[] = (() => {
  const r = rng(51);
  const cores: [string, string][] = [
    ["#e8433a", "#ffffff"],
    ["#2f7fd8", "#ffffff"],
    ["#f2c12e", "#e8433a"],
    ["#3fae7a", "#ffffff"],
    ["#ff8ab0", "#ffffff"],
    ["#ff8a3a", "#2f7fd8"],
  ];
  const out: { p: V3; cor: [string, string] }[] = [];
  for (let i = 0; i < 26; i++) {
    const x = -70 + i * 5.6 + (r() - 0.5) * 2.5;
    const z = -3 - r() * 10;
    if (Math.abs(x) < 4 && z > -9) continue; // deixa um espaço livre no meio
    out.push({ p: [x, 0, z], cor: cores[i % cores.length] });
  }
  return out;
})();
export const COQUEIROS: V3[] = Array.from({ length: 16 }, (_, i) => [-118 + i * 16 + (i % 2) * 3, 0.15, 7.3] as V3);
export type PraiaProps = { t: number; preset?: Preset; sol?: number; alvoSombra?: V3; tamSombra?: number; barracas?: boolean; carros?: boolean; vento?: number; mar?: number; nevoa?: [string, number, number] };
export const Praia: React.FC<PraiaProps> = ({ t, preset = "dia", sol = 1, alvoSombra = [0, 0, 0], tamSombra = 30, barracas = true, carros = true, vento = 0, nevoa }) => {
  const pal: Pal = PRESETS[preset];
  const mats = useMemo(() => {
    const cal = tCalcadao().clone();
    cal.wrapS = cal.wrapT = THREE.RepeatWrapping;
    cal.repeat.set(100, 2);
    cal.needsUpdate = true;
    const are = tAreia().clone();
    are.wrapS = are.wrapT = THREE.RepeatWrapping;
    are.repeat.set(60, 8);
    are.needsUpdate = true;
    const asf = tAsfalto().clone();
    asf.wrapS = asf.wrapT = THREE.RepeatWrapping;
    asf.repeat.set(60, 1);
    asf.needsUpdate = true;
    asf.rotation = 0;
    const nrm = waterNormalTex([40, 40]);
    return {
      cal: new THREE.MeshStandardMaterial({ map: cal, roughness: 0.75 }),
      areia: new THREE.MeshStandardMaterial({ map: are, roughness: 0.95 }),
      areiaMolhada: new THREE.MeshStandardMaterial({ color: "#c9b07a", roughness: 0.4 }),
      asf: new THREE.MeshStandardMaterial({ map: asf, roughness: 0.85 }),
      meio: new THREE.MeshStandardMaterial({ color: "#d8d2c4", roughness: 0.8 }),
      mar: new THREE.MeshStandardMaterial({ color: pal.agua, roughness: 0.12, metalness: 0.1, normalMap: nrm, normalScale: new THREE.Vector2(0.45, 0.45), envMapIntensity: 1.1 }),
      espuma: new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, opacity: 0.75, depthWrite: false, fog: true }),
      nrm,
    };
  }, [pal]);
  mats.mar.color.set(preset === "dourado" ? "#4f9aa6" : "#2f9fc0");
  mats.nrm.offset.set(t * 0.01, t * 0.016);
  const predios = useMemo(() => gerarPredios(61, -150, 150, PRAIA.predios, 22, 58, -1), []);
  const carrosPar = useMemo(() => {
    const r = rng(71);
    return Array.from({ length: 14 }, (_, i) => ({ x: -90 + i * 13 + r() * 3, cor: CORES_CARRO[i % CORES_CARRO.length] }));
  }, []);
  const ondas = [0, 1, 2].map((k) => {
    const u = (t * 0.18 + k / 3) % 1;
    return { z: PRAIA.mar - 6 + u * 6.2, op: Math.sin(u * Math.PI) * 0.8 };
  });
  return (
    <>
      <Ambiente pal={pal} />
      <fog attach="fog" args={nevoa ?? [pal.fog, pal.fogNear, pal.fogFar + 160]} />
      <Sol pal={pal} alvo={alvoSombra} tam={tamSombra} i={sol} />
      <Ceu pal={pal} />
      <Nuvens pal={pal} />
      {/* mar e fundo de areia molhada */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.3, -420]} material={mats.mar}>
        <planeGeometry args={[1600, 800]} />
      </mesh>
      <mesh rotation={[-Math.PI / 2 + 0.085, 0, 0]} position={[0, -0.6, PRAIA.areia0 - 7]} material={mats.areiaMolhada} receiveShadow>
        <planeGeometry args={[400, 14.2]} />
      </mesh>
      {ondas.map((o, i) => (
        <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.27 + i * 0.002, o.z]}>
          <planeGeometry args={[400, 0.7]} />
          <meshBasicMaterial attach="material" color="#ffffff" transparent opacity={o.op} depthWrite={false} />
        </mesh>
      ))}
      {/* areia seca */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, (PRAIA.areia0 + PRAIA.calcadao[0]) / 2]} material={mats.areia} receiveShadow>
        <planeGeometry args={[400, PRAIA.calcadao[0] - PRAIA.areia0]} />
      </mesh>
      {/* calçadão (degrau de 15 cm) */}
      <mesh position={[0, 0.075, (PRAIA.calcadao[0] + PRAIA.calcadao[1]) / 2]} material={[mats.meio, mats.meio, mats.cal, mats.meio, mats.meio, mats.meio]} receiveShadow>
        <boxGeometry args={[400, 0.15, PRAIA.calcadao[1] - PRAIA.calcadao[0]]} />
      </mesh>
      {/* rua */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.0, (PRAIA.rua[0] + PRAIA.rua[1]) / 2]} material={mats.asf} receiveShadow>
        <planeGeometry args={[400, PRAIA.rua[1] - PRAIA.rua[0]]} />
      </mesh>
      {/* calçada do lado dos prédios */}
      <mesh position={[0, 0.075, (PRAIA.rua[1] + PRAIA.predios) / 2]} material={mats.meio} receiveShadow>
        <boxGeometry args={[400, 0.15, PRAIA.predios - PRAIA.rua[1]]} />
      </mesh>
      <Predios lista={predios} />
      {COQUEIROS.map((p, i) => (
        <Coqueiro key={i} p={p} r={i * 1.3} s={0.9 + (i % 3) * 0.08} vento={vento * Math.sin(t * 2 + i)} />
      ))}
      <group position={[-38, 0, 3.6]}>
        <Quiosque cor="#2f9fc0" nome="COCO" />
      </group>
      <group position={[34, 0, 3.6]}>
        <Quiosque cor="#e8433a" nome="AÇAÍ" />
      </group>
      <group position={[22, 0, -8]}>
        <PostoSalva />
      </group>
      {barracas &&
        BARRACAS_PRAIA.map((b, i) => (
          <group key={i} position={b.p}>
            <GuardaSol cor={b.cor} sem={i % 3 === 0} />
          </group>
        ))}
      {carros &&
        carrosPar.map((c, i) => (
          <group key={i} position={[c.x, 0, PRAIA.rua[1] - 1.4]} rotation={[0, i % 2 ? 0 : Math.PI, 0]}>
            <Carro cor={c.cor} />
          </group>
        ))}
      {/* postes do calçadão */}
      {Array.from({ length: 12 }, (_, i) => (
        <group key={`p${i}`} position={[-110 + i * 20, 0.15, 13.4]}>
          <mesh position={[0, 3, 0]} material={M("#e8e8e4", 0.5, 0.3)}>
            <cylinderGeometry args={[0.07, 0.09, 6, 8]} />
          </mesh>
          <mesh position={[0, 6.05, -0.4]} material={M("#ffffff", 0.3, 0, "#fff6e0", preset === "dourado" ? 1.5 : 0.2)}>
            <boxGeometry args={[0.35, 0.12, 0.9]} />
          </mesh>
        </group>
      ))}
    </>
  );
};

// ================= CENTRO =================
export const CENTRO = { rua: 7, calcada: 11, banco: -11 };
const Banco: React.FC<{ noite?: boolean }> = ({ noite }) => {
  const placa = useMemo(() => new THREE.MeshStandardMaterial({ map: tTexto("banco", "BANCO CENTRAL", "#1f3a5f", "#ffd23a", 1024, 128, 0.62), roughness: 0.5, emissive: new THREE.Color("#ffffff"), emissiveMap: tTexto("banco", "BANCO CENTRAL", "#1f3a5f", "#ffd23a", 1024, 128, 0.62), emissiveIntensity: noite ? 0.8 : 0.08 }), [noite]);
  const pedra = M("#e9e2d2", 0.8);
  return (
    <group position={[0, 0.15, CENTRO.banco]}>
      <mesh position={[0, 8, -14]} material={pedra} castShadow receiveShadow>
        <boxGeometry args={[26, 16, 20]} />
      </mesh>
      {/* escadaria */}
      {[0, 1, 2].map((k) => (
        <mesh key={k} position={[0, 0.15 + k * 0.3, -0.2 - k * 0.6]} material={pedra} receiveShadow castShadow>
          <boxGeometry args={[18, 0.3, 1.2 + (2 - k) * 0.01]} />
        </mesh>
      ))}
      {/* colunas */}
      {Array.from({ length: 6 }, (_, i) => (
        <mesh key={i} position={[-7.5 + i * 3, 5.5, -2.4]} material={M("#f4efe4", 0.7)} castShadow>
          <cylinderGeometry args={[0.55, 0.6, 9.4, 16]} />
        </mesh>
      ))}
      {/* frontão */}
      <mesh position={[0, 10.6, -2.4]} material={pedra} castShadow>
        <boxGeometry args={[20, 1.2, 2]} />
      </mesh>
      <mesh position={[0, 12.2, -2.4]} rotation={[Math.PI / 2, 0, 0]} scale={[1, 1, 0.35]} material={pedra} castShadow>
        <cylinderGeometry args={[10.5, 10.5, 2, 3, 1, false, -Math.PI / 2 - Math.PI / 3, (2 * Math.PI) / 3]} />
      </mesh>
      <mesh position={[0, 10.6, -1.38]} material={placa}>
        <planeGeometry args={[14, 1.0]} />
      </mesh>
      {/* porta de vidro */}
      <mesh position={[0, 2.6, -3.98]} material={M("#2a3e56", 0.1, 0.6, noite ? "#ffe0a0" : undefined, 0.6)}>
        <planeGeometry args={[4, 4.4]} />
      </mesh>
      {[-1, 1].map((s) => (
        <mesh key={s} position={[s * 8.5, 5, -3.98]} material={M("#2a3e56", 0.1, 0.6, noite ? "#ffe0a0" : undefined, 0.4)}>
          <planeGeometry args={[2.2, 3.4]} />
        </mesh>
      ))}
    </group>
  );
};
const NEONS: { x: number; z: number; y: number; txt: string; cor: string; r: number }[] = [
  { x: -24, z: CENTRO.calcada + 0.4, y: 4.5, txt: "PIZZA", cor: "#ff4fa0", r: Math.PI },
  { x: 18, z: CENTRO.calcada + 0.4, y: 6, txt: "HOTEL", cor: "#4ff0ff", r: Math.PI },
  { x: -36, z: -CENTRO.calcada - 0.4, y: 5, txt: "CINEMA", cor: "#ffd23a", r: 0 },
  { x: 30, z: -CENTRO.calcada - 0.4, y: 4, txt: "LANCHES", cor: "#8aff6a", r: 0 },
  { x: 46, z: CENTRO.calcada + 0.4, y: 5, txt: "24H", cor: "#ff6a3a", r: Math.PI },
];
const Neon: React.FC<{ txt: string; cor: string; forca: number }> = ({ txt, cor, forca }) => {
  const tex = useMemo(
    () =>
      canvasTex(`h-neon-${txt}`, 512, 160, (ctx, w, h) => {
        ctx.fillStyle = "#000";
        ctx.fillRect(0, 0, w, h);
        ctx.font = `900 ${h * 0.66}px sans-serif`;
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        ctx.lineWidth = 10;
        ctx.strokeStyle = "#fff";
        ctx.strokeText(txt, w / 2, h * 0.54);
      }),
    [txt]
  );
  const mat = useMemo(() => new THREE.MeshBasicMaterial({ color: cor, alphaMap: tex, transparent: true, depthWrite: false, toneMapped: false }), [tex, cor]);
  mat.color.set(cor).multiplyScalar(forca);
  return (
    <mesh material={mat}>
      <planeGeometry args={[4.2, 1.3]} />
    </mesh>
  );
};
export type CentroProps = { t: number; noite?: boolean; sol?: number; alvoSombra?: V3; tamSombra?: number; carros?: boolean; flash?: number; nevoa?: [string, number, number]; neon?: number };
export const Centro: React.FC<CentroProps> = ({ t, noite = false, sol = 1, alvoSombra = [0, 0, 0], tamSombra = 30, carros = true, flash = 0, nevoa, neon = 1 }) => {
  const pal: Pal = noite ? PRESETS.noite : PRESETS.dia;
  const mats = useMemo(() => {
    const asf = tAsfalto(noite).clone();
    asf.wrapS = asf.wrapT = THREE.RepeatWrapping;
    asf.rotation = Math.PI / 2;
    asf.repeat.set(1, 50);
    asf.center.set(0.5, 0.5);
    asf.needsUpdate = true;
    return {
      asf: new THREE.MeshStandardMaterial({ map: asf, roughness: noite ? 0.18 : 0.85, metalness: noite ? 0.35 : 0, envMapIntensity: noite ? 1.6 : 1 }),
      calc: new THREE.MeshStandardMaterial({ color: noite ? "#55545a" : "#cfc9bc", roughness: noite ? 0.3 : 0.85, metalness: noite ? 0.2 : 0 }),
    };
  }, [noite]);
  const torres = useMemo(() => {
    const r = rng(noite ? 81 : 81);
    const out: { x: number; z: number; w: number; d: number; h: number; cor: string; face: number; seed: number }[] = [];
    for (const lado of [-1, 1]) {
      let x = -130;
      while (x < 130) {
        const w = 14 + r() * 12;
        if (lado === -1 && Math.abs(x + w / 2) < 18) {
          x += w;
          continue;
        } // espaço do banco
        out.push({ x: x + w / 2, z: lado * (CENTRO.calcada + 0.5), w, d: 18, h: 30 + r() * 70, cor: ["#5f86a8", "#4a6f8f", "#7fa6c0", "#3c5f7c", "#6c94a6"][Math.floor(r() * 5)], face: lado, seed: Math.floor(r() * 1000) });
        x += w + 2 + r() * 3;
      }
    }
    return out;
  }, [noite]);
  const torreMats = useMemo(
    () =>
      torres.map((q) => {
        const tex = tVidro(`${q.cor}${q.seed % 5}`, q.cor, noite, q.seed % 5).clone();
        tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
        tex.repeat.set(q.w / 18, q.h / 40);
        tex.needsUpdate = true;
        return new THREE.MeshStandardMaterial({ map: tex, roughness: 0.12, metalness: 0.55, envMapIntensity: 1.3, emissive: new THREE.Color(noite ? "#ffffff" : "#000000"), emissiveMap: noite ? tex : null, emissiveIntensity: noite ? 0.5 : 0 });
      }),
    [torres, noite]
  );
  const carrosLista = useMemo(() => {
    const r = rng(91);
    return Array.from({ length: 10 }, (_, i) => ({ x: -80 + i * 17 + r() * 4, z: i % 2 ? -4.6 : 4.6, cor: CORES_CARRO[(i * 3) % CORES_CARRO.length], v: 4 + r() * 4 }));
  }, []);
  return (
    <>
      <Ambiente pal={pal} />
      <fog attach="fog" args={nevoa ?? (noite ? ["#141a2e", 20, 190] : [pal.fog, pal.fogNear, pal.fogFar])} />
      <Sol pal={pal} alvo={alvoSombra} tam={tamSombra} i={sol} />
      <Ceu pal={pal} />
      {!noite && <Nuvens pal={pal} />}
      {flash > 0 && <ambientLight intensity={flash * 6} color="#cfe0ff" />}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]} material={mats.asf} receiveShadow>
        <planeGeometry args={[400, CENTRO.rua * 2]} />
      </mesh>
      {[-1, 1].map((s) => (
        <mesh key={s} position={[0, 0.075, s * (CENTRO.rua + (CENTRO.calcada - CENTRO.rua) / 2)]} material={mats.calc} receiveShadow>
          <boxGeometry args={[400, 0.15, CENTRO.calcada - CENTRO.rua]} />
        </mesh>
      ))}
      {/* faixa de pedestre em frente ao banco */}
      {Array.from({ length: 7 }, (_, i) => (
        <mesh key={`fx${i}`} rotation={[-Math.PI / 2, 0, 0]} position={[-14, 0.005, -6 + i * 2]} material={M("#ecead8", 0.8)} receiveShadow>
          <planeGeometry args={[3, 0.9]} />
        </mesh>
      ))}
      {torres.map((q, i) => (
        <mesh key={i} position={[q.x, q.h / 2, q.z + (q.face * q.d) / 2]} material={torreMats[i]} castShadow receiveShadow>
          <boxGeometry args={[q.w, q.h, q.d]} />
        </mesh>
      ))}
      <Banco noite={noite} />
      {/* postes */}
      {Array.from({ length: 14 }, (_, i) => {
        const x = -130 + i * 20;
        const z = (i % 2 ? 1 : -1) * (CENTRO.rua + 0.6);
        return (
          <group key={`pt${i}`} position={[x, 0.15, z]}>
            <mesh position={[0, 3.5, 0]} material={M("#3a3e46", 0.5, 0.5)}>
              <cylinderGeometry args={[0.08, 0.11, 7, 8]} />
            </mesh>
            <mesh position={[0, 7, -Math.sign(z) * 0.8]} material={M("#3a3e46", 0.5, 0.5)}>
              <boxGeometry args={[0.12, 0.12, 1.6]} />
            </mesh>
            <mesh position={[0, 6.9, -Math.sign(z) * 1.5]} material={M("#ffffff", 0.3, 0, noite ? "#ffd9a0" : "#ffffff", noite ? 5 : 0.1)}>
              <boxGeometry args={[0.4, 0.1, 0.7]} />
            </mesh>
          </group>
        );
      })}
      {noite &&
        NEONS.map((n, i) => (
          <group key={`n${i}`} position={[n.x, n.y, n.z]} rotation={[0, n.r, 0]}>
            <Neon txt={n.txt} cor={n.cor} forca={neon * (1.6 + 0.4 * Math.sin(t * 7 + i * 2))} />
          </group>
        ))}
      {noite && (
        <>
          <pointLight position={[-24, 4, CENTRO.calcada - 1]} color="#ff4fa0" intensity={60 * neon} distance={22} decay={2} />
          <pointLight position={[18, 5.5, CENTRO.calcada - 1]} color="#4ff0ff" intensity={60 * neon} distance={22} decay={2} />
          <pointLight position={[-36, 5, -CENTRO.calcada + 1]} color="#ffd23a" intensity={50 * neon} distance={22} decay={2} />
          <pointLight position={[0, 6.5, -CENTRO.rua]} color="#ffd9a0" intensity={40} distance={20} decay={2} />
        </>
      )}
      {carros &&
        carrosLista.map((c, i) => {
          const x = (((c.x + (c.z > 0 ? -1 : 1) * c.v * t + 200) % 260) + 260) % 260 - 130;
          return (
            <group key={`c${i}`} position={[x, 0, c.z]} rotation={[0, c.z > 0 ? Math.PI : 0, 0]}>
              <Carro cor={c.cor} giroRoda={t * c.v * 2.6} farol={noite ? 1 : 0} />
            </group>
          );
        })}
    </>
  );
};
