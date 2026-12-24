// A sala de aula do filme 5: taco no chão, barra pintada, janelões com pôr do sol, carteiras, armário, ventilador
// e o quadro-negro vivo (ondula, racha, vira boca).
import * as THREE from "three";
import React, { useMemo } from "react";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { canvasTex } from "../bussola/lib/tex";
import { clamp, lerp, rng, smooth, V3 } from "../bussola/lib/util";
import { AmbienteCor, Luz } from "../sombras/interiores";
import { desenhoTex } from "../heroi/casa";
import { Escrita, Poeira, Vazio } from "./giz";

export const S5 = { x: 3.9, zf: -4.4, zt: 5.4, h: 3.4 }; // meia largura, parede do quadro, parede do fundo, pé-direito
export const QD = { w: 4.7, h: 1.6, y: 1.78, z: -4.36 };
export const COLS = [-2.4, -0.8, 0.8, 2.4];
export const LINHAS = [-1.35, 0.35, 2.05];
export const CADEIRA_CAIO: V3 = [0, 0, 3.95];

const mcache = new Map<string, THREE.MeshStandardMaterial>();
const M = (c: string, r = 0.8, m = 0) => {
  const k = `${c}|${r}|${m}`;
  if (!mcache.has(k)) mcache.set(k, new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m }));
  return mcache.get(k)!;
};
const caixa = (w: number, h: number, d: number, p: V3, r = 0.012, rot?: V3) => {
  const g = new RoundedBoxGeometry(w, h, d, 2, Math.min(r, w / 2.1, h / 2.1, d / 2.1));
  if (rot) g.rotateX(rot[0]).rotateY(rot[1]).rotateZ(rot[2]);
  g.translate(...p);
  return g;
};
const cano = (a: V3, b: V3, r = 0.014) => {
  const A = new THREE.Vector3(...a),
    B = new THREE.Vector3(...b);
  const g = new THREE.CylinderGeometry(r, r, A.distanceTo(B), 8);
  g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.clone().sub(A).normalize()));
  g.translate((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2);
  return g;
};
const junta = (l: THREE.BufferGeometry[]) => mergeGeometries(l.map((g) => (g.index ? g.toNonIndexed() : g)))!;

// ---------- texturas ----------
const tacoTex = () =>
  canvasTex(
    "taco5",
    1024,
    1024,
    (ctx, w) => {
      const r = rng(3);
      const n = 4,
        c = w / n,
        l = 4;
      for (let i = 0; i < n; i++)
        for (let j = 0; j < n; j++) {
          const deitado = (i + j) % 2;
          for (let k = 0; k < l; k++) {
            const x = i * c + (deitado ? 0 : (k * c) / l),
              y = j * c + (deitado ? (k * c) / l : 0);
            const ww = deitado ? c : c / l,
              hh = deitado ? c / l : c;
            ctx.fillStyle = `hsl(${22 + r() * 8},${46 + r() * 12}%,${26 + r() * 13}%)`;
            ctx.fillRect(x, y, ww, hh);
            for (let q = 0; q < 14; q++) {
              ctx.fillStyle = `rgba(${r() > 0.5 ? "255,220,170" : "30,12,4"},${0.05 + r() * 0.09})`;
              if (deitado) ctx.fillRect(x, y + r() * hh, ww, 1 + r() * 3);
              else ctx.fillRect(x + r() * ww, y, 1 + r() * 3, hh);
            }
            ctx.strokeStyle = "rgba(20,8,2,0.75)";
            ctx.lineWidth = 3;
            ctx.strokeRect(x, y, ww, hh);
          }
        }
    },
    { repeat: [6, 7] }
  );
const paredeTex = (k: string, larg: number) =>
  canvasTex(`parede5-${k}`, 1024, 1024, (ctx, w, h) => {
    ctx.fillStyle = "#efe3c4";
    ctx.fillRect(0, 0, w, h);
    const r = rng(k.length * 7 + 1);
    const barra = h * 0.62; // barra pintada até 1,3 m
    ctx.fillStyle = "#4f9c94";
    ctx.fillRect(0, barra, w, h - barra);
    ctx.fillStyle = "#2f6f6a";
    ctx.fillRect(0, barra - 6, w, 14);
    for (let i = 0; i < 260; i++) {
      const x = r() * w,
        y = r() * h,
        s = 10 + r() * 70;
      const g = ctx.createRadialGradient(x, y, 0, x, y, s);
      g.addColorStop(0, `rgba(${r() > 0.5 ? "90,60,30" : "255,255,240"},${0.05 * r()})`);
      g.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = g;
      ctx.fillRect(x - s, y - s, s * 2, s * 2);
    }
    // arranhões de mochila e cadeira na barra
    for (let i = 0; i < 60; i++) {
      ctx.strokeStyle = `rgba(${r() > 0.5 ? "230,240,230" : "20,50,48"},${0.12 + r() * 0.2})`;
      ctx.lineWidth = 1 + r() * 3;
      const x = r() * w,
        y = barra + r() * (h - barra);
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.lineTo(x + (r() - 0.3) * 90, y + (r() - 0.5) * 18);
      ctx.stroke();
    }
    ctx.fillStyle = "#4a2c18";
    ctx.fillRect(0, h * 0.965, w, h * 0.035);
    void larg;
  });
const lousaTex = () =>
  canvasTex("lousa5", 2048, 700, (ctx, w, h) => {
    const g = ctx.createLinearGradient(0, 0, w, h);
    g.addColorStop(0, "#1d4a3c");
    g.addColorStop(0.5, "#22584a");
    g.addColorStop(1, "#193f35");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
    const r = rng(12);
    // marcas de apagador
    for (let i = 0; i < 70; i++) {
      const x = r() * w,
        y = r() * h;
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate(-0.5 + r() * 0.5);
      const gg = ctx.createLinearGradient(0, -34, 0, 34);
      gg.addColorStop(0, "rgba(220,240,230,0)");
      gg.addColorStop(0.5, `rgba(220,240,230,${0.03 + r() * 0.07})`);
      gg.addColorStop(1, "rgba(220,240,230,0)");
      ctx.fillStyle = gg;
      ctx.fillRect(-160 - r() * 160, -34, 320 + r() * 320, 68);
      ctx.restore();
    }
    for (let i = 0; i < 2600; i++) {
      ctx.fillStyle = `rgba(235,250,242,${r() * 0.16})`;
      ctx.fillRect(r() * w, r() * h, 1 + r() * 3, 1 + r() * 2);
    }
  });
const ceuTex = () =>
  canvasTex("ceu5", 512, 512, (ctx, w, h) => {
    const g = ctx.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, "#5a6fc0");
    g.addColorStop(0.35, "#e88a7a");
    g.addColorStop(0.6, "#ffb45a");
    g.addColorStop(0.75, "#ffe09a");
    g.addColorStop(1, "#ffd08a");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
    const r = rng(6);
    for (let i = 0; i < 16; i++) {
      const y = h * (0.15 + r() * 0.45);
      ctx.fillStyle = `rgba(255,${190 + r() * 50},${150 + r() * 60},${0.2 + r() * 0.25})`;
      ctx.beginPath();
      ctx.ellipse(r() * w, y, 50 + r() * 90, 5 + r() * 9, 0, 0, 7);
      ctx.fill();
    }
    // casario e árvores ao longe
    for (let x = 0; x < w; x += 34) {
      const hh = 46 + r() * 60;
      ctx.fillStyle = `hsl(${270 + r() * 30},24%,${26 + r() * 9}%)`;
      ctx.fillRect(x, h * 0.86 - hh, 32, hh + 100);
      ctx.fillStyle = "#ffd88a";
      for (let k = 0; k < 4; k++) if (r() > 0.45) ctx.fillRect(x + 6 + (k % 2) * 13, h * 0.86 - hh + 10 + Math.floor(k / 2) * 18, 6, 8);
    }
    for (let i = 0; i < 60; i++) {
      ctx.fillStyle = `hsl(${140 + r() * 40},26%,${13 + r() * 9}%)`;
      ctx.beginPath();
      ctx.arc(r() * w, h * (0.93 + r() * 0.1), 16 + r() * 26, 0, 7);
      ctx.fill();
    }
  });
const noiteTex = () =>
  canvasTex("noite5", 256, 256, (ctx, w, h) => {
    const g = ctx.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, "#04101a");
    g.addColorStop(0.6, "#0a2c36");
    g.addColorStop(1, "#0f4a48");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
  });

// ---------- carteiras ----------
let _cart: { aco: THREE.BufferGeometry; tampo: THREE.BufferGeometry; assento: THREE.BufferGeometry } | null = null;
const cart = () => {
  if (_cart) return _cart;
  const aco: THREE.BufferGeometry[] = [];
  for (const s of [-1, 1]) {
    aco.push(cano([s * 0.3, 0, -0.32], [s * 0.3, 0.68, -0.4]), cano([s * 0.3, 0, -0.78], [s * 0.3, 0.68, -0.72]), cano([s * 0.3, 0.66, -0.34], [s * 0.3, 0.66, -0.76]));
    aco.push(cano([s * 0.18, 0, -0.12], [s * 0.17, 0.32, -0.08]), cano([s * 0.18, 0, 0.26], [s * 0.17, 0.32, 0.2]), cano([s * 0.17, 0.32, 0.2], [s * 0.17, 0.82, 0.3]));
  }
  aco.push(cano([-0.3, 0.2, -0.76], [0.3, 0.2, -0.76]), cano([-0.3, 0.46, -0.72], [0.3, 0.46, -0.72]), caixa(0.54, 0.02, 0.3, [0, 0.52, -0.56]));
  _cart = {
    aco: junta(aco),
    tampo: junta([caixa(0.76, 0.035, 0.52, [0, 0.7, -0.56], 0.015)]),
    assento: junta([caixa(0.44, 0.035, 0.42, [0, 0.335, 0.05], 0.015), caixa(0.42, 0.2, 0.025, [0, 0.72, 0.285], 0.012, [0.18, 0, 0])]),
  };
  return _cart;
};
const tampoTex = (k: number) =>
  canvasTex(`tampo5-${k}`, 256, 256, (ctx, w, h) => {
    ctx.fillStyle = "#e9dcc0";
    ctx.fillRect(0, 0, w, h);
    const r = rng(k * 9 + 2);
    for (let i = 0; i < 60; i++) {
      ctx.fillStyle = `rgba(120,80,40,${0.05 + r() * 0.08})`;
      ctx.fillRect(0, r() * h, w, 1 + r() * 2);
    }
    // rabiscos de caneta
    ctx.lineWidth = 2;
    for (let i = 0; i < 7; i++) {
      ctx.strokeStyle = r() > 0.5 ? "rgba(30,60,150,0.5)" : "rgba(60,60,60,0.45)";
      const x = 30 + r() * 190,
        y = 30 + r() * 190;
      ctx.beginPath();
      if (r() > 0.6) ctx.arc(x, y, 6 + r() * 9, 0, 7);
      else for (let q = 0; q < 6; q++) ctx.lineTo(x + q * 6, y + (q % 2) * 9);
      ctx.stroke();
    }
  });
const CORCAD = ["#2f7fc0", "#e07a2a", "#3f9a6a", "#c8483a"];
export const Carteira: React.FC<{ k?: number; caderno?: boolean }> = ({ k = 0, caderno = true }) => {
  const g = cart();
  const tp = useMemo(() => new THREE.MeshStandardMaterial({ map: tampoTex(k % 5), roughness: 0.45 }), [k]);
  const cor = CORCAD[k % CORCAD.length];
  return (
    <group>
      <mesh geometry={g.aco} material={M("#8f98a2", 0.35, 0.7)} castShadow />
      <mesh geometry={g.tampo} material={tp} castShadow receiveShadow />
      <mesh geometry={g.assento} material={M(cor, 0.5)} castShadow receiveShadow />
      {caderno && (
        <group position={[-0.12 + (k % 3) * 0.05, 0.724, -0.56]} rotation={[0, 0.12 - (k % 4) * 0.08, 0]}>
          <mesh material={M(["#e05a8a", "#2fa0d8", "#f2c12e", "#3fae7a", "#8a5ad8"][k % 5], 0.7)} castShadow receiveShadow>
            <boxGeometry args={[0.3, 0.012, 0.22]} />
          </mesh>
          <mesh position={[0, 0.009, 0]} material={M("#fbfaf4", 0.9)} receiveShadow>
            <boxGeometry args={[0.28, 0.008, 0.2]} />
          </mesh>
          <mesh position={[0.24, 0.006, 0.02]} rotation={[Math.PI / 2, 0, 0.4]} material={M(["#f2c12e", "#e8433a", "#2f6fc4"][k % 3], 0.5)} castShadow>
            <cylinderGeometry args={[0.008, 0.008, 0.18, 8]} />
          </mesh>
        </group>
      )}
    </group>
  );
};
// carteira antiga do Caio: madeira escura e ferro, com risquinhos contados e o nome entalhado
const velhaTex = () =>
  canvasTex("velha5", 1024, 700, (ctx, w, h) => {
    ctx.fillStyle = "#5a3820";
    ctx.fillRect(0, 0, w, h);
    const r = rng(33);
    for (let i = 0; i < 160; i++) {
      ctx.fillStyle = `rgba(${r() > 0.5 ? "20,8,2" : "190,130,80"},${0.06 + r() * 0.12})`;
      ctx.fillRect(0, r() * h, w, 1 + r() * 4);
    }
    // contagem dos anos em grupos de cinco
    ctx.lineCap = "round";
    for (let g = 0; g < 8; g++) {
      const x = 90 + (g % 4) * 230,
        y = 70 + Math.floor(g / 4) * 190;
      for (let pass = 0; pass < 2; pass++) {
        ctx.strokeStyle = pass ? "#eadfc8" : "rgba(15,6,2,0.8)";
        ctx.lineWidth = pass ? 7 : 13;
        for (let k = 0; k < 4; k++) {
          ctx.beginPath();
          ctx.moveTo(x + k * 32, y + r() * 8);
          ctx.lineTo(x + k * 32 + 5, y + 110 + r() * 10);
          ctx.stroke();
        }
        ctx.beginPath();
        ctx.moveTo(x - 20, y + 95);
        ctx.lineTo(x + 122, y + 20);
        ctx.stroke();
      }
    }
    ctx.font = "150px Giz";
    ctx.fillStyle = "rgba(15,6,2,0.8)";
    ctx.fillText("Caio Luz", 256, 616);
    ctx.fillStyle = "#eadfc8";
    ctx.fillText("Caio Luz", 250, 610);
  });
let _velha: { mad: THREE.BufferGeometry; ferro: THREE.BufferGeometry } | null = null;
export const CarteiraVelha: React.FC = () => {
  if (!_velha) {
    const mad = [caixa(0.86, 0.04, 0.54, [0, 0.7, -0.57], 0.012), caixa(0.8, 0.12, 0.02, [0, 0.63, -0.82]), caixa(0.02, 0.13, 0.5, [-0.41, 0.63, -0.57]), caixa(0.02, 0.13, 0.5, [0.41, 0.63, -0.57]), caixa(0.5, 0.04, 0.44, [0, 0.335, 0.05]), caixa(0.48, 0.1, 0.03, [0, 0.6, 0.27], 0.01, [0.12, 0, 0]), caixa(0.48, 0.12, 0.03, [0, 0.8, 0.3], 0.01, [0.12, 0, 0])];
    const fe: THREE.BufferGeometry[] = [];
    for (const s of [-1, 1]) {
      fe.push(cano([s * 0.36, 0, -0.34], [s * 0.36, 0.6, -0.5], 0.02), cano([s * 0.36, 0, -0.82], [s * 0.36, 0.6, -0.66], 0.02), cano([s * 0.36, 0.02, -0.84], [s * 0.36, 0.02, -0.3], 0.022));
      fe.push(cano([s * 0.2, 0, -0.14], [s * 0.2, 0.32, -0.02], 0.018), cano([s * 0.2, 0, 0.3], [s * 0.2, 0.32, 0.18], 0.018), cano([s * 0.2, 0.32, 0.2], [s * 0.2, 0.86, 0.32], 0.018));
    }
    _velha = { mad: junta(mad), ferro: junta(fe) };
  }
  const tp = useMemo(() => new THREE.MeshStandardMaterial({ map: velhaTex(), roughness: 0.6 }), []);
  return (
    <group>
      <mesh geometry={_velha.mad} material={M("#5e3a20", 0.65)} castShadow receiveShadow />
      <mesh geometry={_velha.ferro} material={M("#23262a", 0.5, 0.6)} castShadow />
      <mesh position={[0, 0.7225, -0.57]} rotation={[-Math.PI / 2, 0, 0]} material={tp} receiveShadow>
        <planeGeometry args={[0.84, 0.52]} />
      </mesh>
    </group>
  );
};

// ---------- quadro vivo ----------
export type Quadro5 = { onda?: number; racha?: number; abre?: number; cicatriz?: number };
const NXQ = 90,
  NYQ = 10;
const jag = (x: number) => Math.sin(x * 7.3) * 0.07 + Math.sin(x * 17.1 + 1) * 0.045 + Math.sin(x * 41 + 2) * 0.02;
export const vaoQuadro = (x: number, abre: number) => abre * 0.72 * Math.pow(Math.max(0, 1 - Math.pow(Math.abs(x) / 2.2, 2.2)), 0.6);
const LouçaMetade: React.FC<{ lado: 1 | -1; q: Quadro5; t: number }> = ({ lado, q, t }) => {
  const { geo, mat } = useMemo(() => {
    const geo = new THREE.PlaneGeometry(1, 1, NXQ, NYQ);
    if (lado < 0) {
      // a metade de baixo é espelhada: inverte os triângulos para a frente ficar virada para a sala
      const ix = geo.index!;
      for (let i = 0; i < ix.count; i += 3) {
        const a = ix.getX(i);
        ix.setX(i, ix.getX(i + 1));
        ix.setX(i + 1, a);
      }
    }
    const mat = new THREE.MeshStandardMaterial({ map: lousaTex(), roughness: 0.75, side: THREE.DoubleSide });
    return { geo, mat };
  }, [lado]);
  const P = geo.getAttribute("position") as THREE.BufferAttribute,
    UVs = geo.getAttribute("uv") as THREE.BufferAttribute;
  const ab = q.abre ?? 0,
    on = q.onda ?? 0,
    fenda = (q.racha ?? 0) * 0.02;
  for (let j = 0; j <= NYQ; j++)
    for (let i = 0; i <= NXQ; i++) {
      const k = j * (NXQ + 1) + i;
      const x = (i / NXQ - 0.5) * QD.w;
      const v = 1 - j / NYQ; // 1 = borda de fora
      const corte = jag(x) * Math.min(1, (q.racha ?? 0) * 3 + ab * 3);
      const yf = lado * (QD.h / 2);
      const yo = corte; // posição original da borda de dentro
      const yd = corte + lado * (fenda * (0.6 + Math.sin(x * 23) * 0.4) + vaoQuadro(x, ab));
      const y = lerp(yd, yf, v);
      const beiço = ab * Math.pow(1 - v, 2) * 0.42 * Math.max(0, 1 - Math.pow(Math.abs(x) / 2.3, 4));
      const w = on * (0.05 * Math.sin(x * 4.2 - t * 9) * Math.cos(y * 5 + t * 6) + 0.035 * Math.sin(Math.hypot(x, y * 1.6) * 9 - t * 14));
      const borda = Math.min(1, (QD.w / 2 - Math.abs(x)) * 5, v > 0.999 ? 0 : 1);
      P.setXYZ(k, x, y, beiço + w * borda);
      UVs.setXY(k, x / QD.w + 0.5, lerp(yo, yf, v) / QD.h + 0.5);
    }
  P.needsUpdate = UVs.needsUpdate = true;
  geo.computeVertexNormals();
  if (lado > 0) {
    // mantém a frente virada para a sala nas duas metades
    const N = geo.getAttribute("normal") as THREE.BufferAttribute;
    for (let i = 0; i < N.count; i++) if (N.getZ(i) < 0) N.setXYZ(i, -N.getX(i), -N.getY(i), -N.getZ(i));
  } else {
    const N = geo.getAttribute("normal") as THREE.BufferAttribute;
    for (let i = 0; i < N.count; i++) if (N.getZ(i) < 0) N.setXYZ(i, -N.getX(i), -N.getY(i), -N.getZ(i));
  }
  return <mesh geometry={geo} material={mat} receiveShadow frustumCulled={false} />;
};
export const CORES_GIZ = ["#ffffff", "#ffe15a", "#ff8ac0", "#7fd8ff", "#9dff9a", "#ffb05a", "#c9a0ff"];
const Dentes: React.FC<{ q: Quadro5; t: number }> = ({ q, t }) => {
  const ab = q.abre ?? 0;
  const g = useMemo(() => {
    const c = new THREE.CylinderGeometry(0.03, 0.05, 1, 12);
    c.translate(0, 0.5, 0);
    return c;
  }, []);
  if (ab < 0.03) return null;
  const itens: React.ReactNode[] = [];
  for (const lado of [1, -1] as const)
    for (let i = 0; i < 27; i++) {
      const x = -1.95 + (i / 26) * 3.9 + (lado > 0 ? 0 : 0.07);
      const y = jag(x) + lado * vaoQuadro(x, ab);
      const l = (0.2 + 0.2 * Math.abs(Math.sin(i * 2.7 + lado))) * Math.min(1, ab * 1.6) * (1 - Math.pow(Math.abs(x) / 2.3, 4) * 0.6);
      itens.push(
        <mesh key={`${lado}${i}`} geometry={g} position={[x, y + lado * 0.03, 0.34 * ab]} rotation={[lado > 0 ? 0.35 : -0.35, 0, (lado > 0 ? Math.PI : 0) + Math.sin(i * 5.1) * 0.14 + Math.sin(t * 7 + i) * 0.03]} scale={[1, l, 1]} castShadow>
          <meshStandardMaterial color={i % 6 === 3 ? CORES_GIZ[1 + ((i + (lado > 0 ? 0 : 3)) % 6)] : "#f4f7f9"} roughness={0.9} />
        </mesh>
      );
    }
  return <>{itens}</>;
};
export const QuadroVivo: React.FC<{ q: Quadro5; t: number }> = ({ q, t }) => {
  const ab = q.abre ?? 0;
  const rc = q.racha ?? 0;
  const linha = useMemo(() => {
    const pts: V3[] = [];
    for (let i = 0; i <= 120; i++) {
      const x = -2.32 + (i / 120) * 4.64;
      pts.push([x, jag(x), 0.09]);
    }
    const c = new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p)));
    return new THREE.TubeGeometry(c, 240, 0.011, 5);
  }, []);
  const idx = linha.index!.count;
  linha.setDrawRange(0, Math.round((idx * clamp(rc)) / 30) * 30);
  const L = QD.w / 2 + 0.06,
    A = QD.h / 2 + 0.06;
  return (
    <group position={[0, QD.y, QD.z]}>
      <LouçaMetade lado={1} q={q} t={t} />
      <LouçaMetade lado={-1} q={q} t={t} />
      {ab > 0.01 && <Vazio t={t} p={[0, 0, -0.55]} tam={[2.5, 1.25, 1.5]} forca={0.6 + ab * 0.8} />}
      <Dentes q={q} t={t} />
      {rc > 0.01 && ab < 0.05 && (
        <mesh geometry={linha} position={[0, 0, q.cicatriz ? -0.082 : 0]}>
          <meshBasicMaterial color={q.cicatriz ? "#123a30" : "#a8ffe0"} toneMapped={false} />
        </mesh>
      )}
      {/* moldura e calha do giz */}
      {[
        [0, A, QD.w + 0.24, 0.12],
        [0, -A, QD.w + 0.24, 0.12],
      ].map((m, i) => (
        <mesh key={i} position={[m[0], m[1], 0.02]} material={M("#8a5a30", 0.55)} castShadow receiveShadow>
          <boxGeometry args={[m[2], m[3], 0.09]} />
        </mesh>
      ))}
      {[-1, 1].map((s) => (
        <mesh key={s} position={[s * L, 0, 0.02]} material={M("#8a5a30", 0.55)} castShadow receiveShadow>
          <boxGeometry args={[0.12, QD.h + 0.24, 0.09]} />
        </mesh>
      ))}
      <mesh position={[0, -A - 0.05, 0.1]} material={M("#a06a3a", 0.55)} castShadow receiveShadow>
        <boxGeometry args={[QD.w * 0.8, 0.03, 0.14]} />
      </mesh>
      {CORES_GIZ.slice(0, 6).map((c, i) => (
        <mesh key={c} position={[-1.2 + i * 0.13, -A - 0.022, 0.1 + (i % 2) * 0.02]} rotation={[0, 0.3 * i, Math.PI / 2]} castShadow>
          <cylinderGeometry args={[0.012, 0.014, 0.09, 10]} />
          <meshStandardMaterial color={c} roughness={0.95} />
        </mesh>
      ))}
      <group position={[1.1, -A - 0.005, 0.1]}>
        <mesh material={M("#c89a5a", 0.6)} castShadow position={[0, 0.03, 0]}>
          <boxGeometry args={[0.2, 0.035, 0.08]} />
        </mesh>
        <mesh material={M("#3a3f46", 1)} position={[0, 0, 0]}>
          <boxGeometry args={[0.2, 0.03, 0.08]} />
        </mesh>
      </group>
    </group>
  );
};

// ---------- estado da sala ----------
export type Clima = { sol: number; lamp: number; magia: number; noite: number }; // 0..1 cada
export const DIA: Clima = { sol: 1, lamp: 0.55, magia: 0, noite: 0 };
export const APAGADA: Clima = { sol: 0.1, lamp: 0, magia: 0, noite: 1 };
export const ASSOMBRADA: Clima = { sol: 0.16, lamp: 0.5, magia: 0.25, noite: 1 };
export const TERROR: Clima = { sol: 0.22, lamp: 0.28, magia: 1, noite: 1 };
export const mixClima = (a: Clima, b: Clima, u: number): Clima => ({ sol: lerp(a.sol, b.sol, u), lamp: lerp(a.lamp, b.lamp, u), magia: lerp(a.magia, b.magia, u), noite: lerp(a.noite, b.noite, u) });
const JAN = [-2.5, 0.4, 3.3]; // centros z das janelas
const JW = 2.1,
  JH = 1.62,
  JY = 1.95;
export type SalaP = {
  t: number;
  clima?: Clima;
  quadro?: Quadro5;
  lampadas?: [number, number, number, number]; // brilho de cada lâmpada (0..1); padrão = clima.lamp
  velha?: { p?: V3; r?: number };
  semCarteiras?: number[]; // índices de carteiras que sumiram
  semTeto?: boolean;
  semFundo?: boolean;
  semDireita?: boolean;
  semEsquerda?: boolean;
  cabecalho?: boolean; // data e lição escritas no quadro
  porta?: number; // 0 fechada .. 1 aberta
  raios?: number;
};
export const posAluno = (i: number): V3 => {
  // 12 lugares: linha 0 = primeira fileira; Téo é o 5 (linha 1, col 1), Malu é o 6
  return [COLS[i % 4], 0, LINHAS[Math.floor(i / 4)]];
};
export const Sala5: React.FC<SalaP> = ({ t, clima = DIA, quadro = {}, lampadas, velha = {}, semCarteiras = [], semTeto, semFundo, semDireita, semEsquerda, cabecalho = true, porta = 0, raios = 1 }) => {
  const m = useMemo(() => {
    const chao = new THREE.MeshStandardMaterial({ map: tacoTex(), roughness: 0.42 });
    const pf = new THREE.MeshStandardMaterial({ map: paredeTex("frente", 8), roughness: 0.85 });
    const pl = new THREE.MeshStandardMaterial({ map: paredeTex("lado", 10), roughness: 0.85 });
    const ceu = new THREE.MeshBasicMaterial({ map: ceuTex(), toneMapped: false });
    const noite = new THREE.MeshBasicMaterial({ map: noiteTex(), toneMapped: false, transparent: true });
    return { chao, pf, pl, ceu, noite };
  }, []);
  m.noite.opacity = clima.noite;
  m.ceu.color.setScalar(1.15);
  const lp = lampadas ?? ([clima.lamp, clima.lamp, clima.lamp, clima.lamp] as [number, number, number, number]);
  const ml = (lp[0] + lp[1] + lp[2] + lp[3]) / 4;
  // parede com UV contínua: pedaços de caixa mapeados pela posição
  const parede = (z0: number, z1: number, y0: number, y1: number, key: string) => {
    const w = z1 - z0,
      h = y1 - y0;
    const L = S5.zt - S5.zf;
    return (
      <mesh key={key} position={[-S5.x - 0.09, (y0 + y1) / 2, (z0 + z1) / 2]} material={m.pl} castShadow receiveShadow>
        <boxGeometry
          args={[0.18, h, w]}
          onUpdate={(g) => {
            const p = g.getAttribute("position"),
              u = g.getAttribute("uv");
            for (let i = 0; i < p.count; i++) u.setXY(i, (p.getZ(i) + (z0 + z1) / 2 - S5.zf) / L, (p.getY(i) + (y0 + y1) / 2) / S5.h);
          }}
        />
      </mesh>
    );
  };
  const frente = (x0: number, x1: number, y0: number, y1: number, key: string) => (
    <mesh key={key} position={[(x0 + x1) / 2, (y0 + y1) / 2, S5.zf - 0.05]} material={m.pf} receiveShadow>
      <boxGeometry
        args={[x1 - x0, y1 - y0, 0.1]}
        onUpdate={(g) => {
          const p = g.getAttribute("position"),
            u = g.getAttribute("uv");
          for (let i = 0; i < p.count; i++) u.setXY(i, (p.getX(i) + (x0 + x1) / 2 + S5.x) / (2 * S5.x), (p.getY(i) + (y0 + y1) / 2) / S5.h);
        }}
      />
    </mesh>
  );
  const jy0 = JY - JH / 2,
    jy1 = JY + JH / 2;
  const segs: [number, number][] = [];
  let z = S5.zf;
  for (const c of JAN) {
    segs.push([z, c - JW / 2]);
    z = c + JW / 2;
  }
  segs.push([z, S5.zt]);
  const qx = QD.w / 2,
    qy0 = QD.y - QD.h / 2,
    qy1 = QD.y + QD.h / 2;
  return (
    <group>
      {/* luzes: número fixo, só a força muda */}
      <AmbienteCor cor={clima.noite > 0.5 ? "#6f8c98" : "#f4eee8"} forca={lerp(0.36, 0.3, clima.noite)} />
      <ambientLight color={clima.noite > 0.5 ? "#a9b8bc" : "#fff0e0"} intensity={lerp(0.5, 0.42, clima.noite) + ml * 0.25} />
      <Luz pos={[-13, 7.2, 4.5]} alvo={[0, 0.4, 0]} cor={clima.noite > 0.5 ? "#cfe6f4" : "#ffcf9c"} i={clima.noite > 0.5 ? 1.5 + clima.sol * 2 : 3.9 * clima.sol} tam={7.5} />
      <pointLight position={[0, 2.35, -1.7]} color="#eaf4ff" intensity={(lp[0] + lp[1]) * 3.6} distance={9} decay={1.6} />
      <pointLight position={[0, 2.35, 2.4]} color="#eaf4ff" intensity={(lp[2] + lp[3]) * 3.6} distance={9} decay={1.6} />
      <pointLight position={[0, 2.75, -4.0]} color="#8affdc" intensity={clima.magia * 4} distance={8} decay={1.5} />
      {/* chão e teto */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, (S5.zf + S5.zt) / 2]} material={m.chao} receiveShadow>
        <planeGeometry args={[S5.x * 2 + 0.4, S5.zt - S5.zf]} />
      </mesh>
      {!semTeto && (
        <group>
          <mesh rotation={[Math.PI / 2, 0, 0]} position={[0, S5.h, (S5.zf + S5.zt) / 2]} material={M("#e8dcc2", 0.95)} receiveShadow>
            <planeGeometry args={[S5.x * 2 + 0.4, S5.zt - S5.zf]} />
          </mesh>
          {[-2.6, 0.5, 3.6].map((zz) => (
            <mesh key={zz} position={[0, S5.h - 0.09, zz]} material={M("#d8c8a6", 0.9)} receiveShadow>
              <boxGeometry args={[S5.x * 2, 0.18, 0.22]} />
            </mesh>
          ))}
          {([[-1.7, -1.4], [1.7, -1.4], [-1.7, 2.2], [1.7, 2.2]] as [number, number][]).map(([x, zz], i) => (
            <group key={i} position={[x, S5.h - 0.3, zz]}>
              <mesh material={M("#dfe3e6", 0.6)}>
                <boxGeometry args={[1.5, 0.06, 0.28]} />
              </mesh>
              {[-0.07, 0.07].map((d) => (
                <mesh key={d} position={[0, -0.05, d]} rotation={[0, 0, Math.PI / 2]}>
                  <cylinderGeometry args={[0.024, 0.024, 1.4, 10]} />
                  <meshBasicMaterial color={new THREE.Color("#eaf6ff").multiplyScalar(0.12 + lp[i] * 1.9)} toneMapped={false} />
                </mesh>
              ))}
              {[-0.6, 0.6].map((d) => (
                <mesh key={d} position={[d, 0.16, 0]} material={M("#555b60", 0.6)}>
                  <cylinderGeometry args={[0.006, 0.006, 0.3, 5]} />
                </mesh>
              ))}
            </group>
          ))}
          <group position={[0, S5.h - 0.32, 0.5]}>
            <mesh material={M("#f2efe6", 0.5)} castShadow>
              <cylinderGeometry args={[0.12, 0.15, 0.12, 20]} />
            </mesh>
            <mesh position={[0, 0.2, 0]} material={M("#f2efe6", 0.5)}>
              <cylinderGeometry args={[0.02, 0.02, 0.36, 8]} />
            </mesh>
            <group rotation={[0, t * (2.4 - clima.noite * 1.9), 0]}>
              {[0, 1, 2].map((k) => (
                <group key={k} rotation={[0, (k * Math.PI * 2) / 3, 0]}>
                  <mesh position={[0.5, -0.01, 0]} rotation={[0.2, 0, 0]} material={M("#f2efe6", 0.5)} castShadow>
                    <boxGeometry args={[0.8, 0.012, 0.15]} />
                  </mesh>
                </group>
              ))}
            </group>
          </group>
        </group>
      )}
      {/* parede do quadro, com o vão atrás da lousa */}
      {frente(-S5.x - 0.1, -qx, 0, S5.h, "f0")}
      {frente(qx, S5.x + 0.1, 0, S5.h, "f1")}
      {frente(-qx, qx, 0, qy0, "f2")}
      {frente(-qx, qx, qy1, S5.h, "f3")}
      <QuadroVivo q={quadro} t={t} />
      {cabecalho && !(quadro.abre ?? 0) && (
        <group position={[0, QD.y, QD.z + 0.012]}>
          <Escrita texto="Sexta-feira" p={[-1.55, 0.6, 0]} alt={0.26} cor="#ffe15a" brilho={0.95} />
          <Escrita texto="3/4 + 1/2 = ?" p={[1.35, 0.42, 0]} alt={0.3} brilho={0.9} />
          <Escrita texto="lição p. 47" p={[1.45, 0.08, 0]} alt={0.22} cor="#7fd8ff" brilho={0.9} />
        </group>
      )}
      {/* alfabeto em cima do quadro */}
      {"ABCDEFGHIJKLMN".split("").map((l, i) => (
        <group key={l} position={[-2.21 + i * 0.34, 2.93, S5.zf + 0.012]} rotation={[0, 0, Math.sin(i * 3.3) * 0.03]}>
          <mesh material={M(["#fff4d8", "#dff0ff", "#ffe0ea", "#e2f6dc"][i % 4], 0.9)} receiveShadow>
            <planeGeometry args={[0.28, 0.3]} />
          </mesh>
          <Escrita texto={l} p={[0, 0, 0.004]} alt={0.3} cor={["#d8432a", "#1f5fb8", "#2a8a4a", "#8a3aa8"][i % 4]} brilho={0.8} fonte="GizForma" />
        </group>
      ))}
      <Relogio p={[3.0, 2.75, S5.zf + 0.03]} />
      <MesaProf />
      {/* parede das janelas */}
      {!semEsquerda && (
        <group>
          {segs.map(([a, b], i) => parede(a, b, 0, S5.h, `e${i}`))}
          {JAN.map((c, i) => (
            <group key={i}>
              {parede(c - JW / 2, c + JW / 2, 0, jy0, `b${i}`)}
              {parede(c - JW / 2, c + JW / 2, jy1, S5.h, `c${i}`)}
              <group position={[-S5.x - 0.06, JY, c]}>
                {[-1, -0.33, 0.33, 1].map((k) => (
                  <mesh key={k} position={[0, 0, (k * JW) / 2]} material={M("#e9e6da", 0.6)} castShadow>
                    <boxGeometry args={[0.06, JH, Math.abs(k) === 1 ? 0.08 : 0.045]} />
                  </mesh>
                ))}
                {[-1, 0.25, 1].map((k) => (
                  <mesh key={k} position={[0, (k * JH) / 2, 0]} material={M("#e9e6da", 0.6)} castShadow>
                    <boxGeometry args={[0.06, Math.abs(k) === 1 ? 0.08 : 0.045, JW]} />
                  </mesh>
                ))}
                <mesh position={[0.1, -JH / 2 - 0.04, 0]} material={M("#f2eee0", 0.6)} castShadow receiveShadow>
                  <boxGeometry args={[0.2, 0.05, JW + 0.16]} />
                </mesh>
              </group>
              {/* feixe de luz entrando */}
              {clima.sol * raios > 0.02 && <Feixe z={c} op={(clima.noite > 0.5 ? 0.05 : 0.16) * clima.sol * raios} cor={clima.noite > 0.5 ? "#8fe8ff" : "#ffc27a"} />}
            </group>
          ))}
          <mesh position={[-S5.x - 5, 2.6, 0.5]} rotation={[0, Math.PI / 2, 0]} material={m.ceu}>
            <planeGeometry args={[26, 11]} />
          </mesh>
          {clima.noite > 0.01 && (
            <mesh position={[-S5.x - 4.9, 2.6, 0.5]} rotation={[0, Math.PI / 2, 0]} material={m.noite}>
              <planeGeometry args={[26, 11]} />
            </mesh>
          )}
        </group>
      )}
      {!semDireita && <ParedeDireita mat={m.pl} porta={porta} />}
      {!semFundo && <ParedeFundo mat={m.pf} />}
      {/* carteiras */}
      {Array.from({ length: 12 }, (_, i) => (semCarteiras.includes(i) ? null : <group key={i} position={posAluno(i)}><Carteira k={i} /></group>))}
      <group position={velha.p ?? CADEIRA_CAIO} rotation={[0, velha.r ?? 0, 0]}>
        <CarteiraVelha />
      </group>
      <Poeira t={t} c={[-0.6, 1.6, 0.5]} tam={[6.6, 3, 9]} cor={clima.noite > 0.5 ? "#c8fff0" : "#ffdf9f"} op={clima.noite > 0.5 ? 0.5 : 0.75} />
    </group>
  );
};
const Feixe: React.FC<{ z: number; op: number; cor: string }> = ({ z, op, cor }) => {
  const mat = useMemo(() => {
    const tx = canvasTex("feixe5", 128, 64, (ctx, w, h) => {
      const g = ctx.createLinearGradient(0, 0, w, 0);
      g.addColorStop(0, "rgba(255,255,255,1)");
      g.addColorStop(1, "rgba(255,255,255,0)");
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, w, h);
      ctx.globalCompositeOperation = "destination-in";
      const g2 = ctx.createLinearGradient(0, 0, 0, h);
      g2.addColorStop(0, "rgba(0,0,0,0)");
      g2.addColorStop(0.3, "rgba(0,0,0,1)");
      g2.addColorStop(0.7, "rgba(0,0,0,1)");
      g2.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = g2;
      ctx.fillRect(0, 0, w, h);
    });
    return new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, toneMapped: false });
  }, []);
  mat.opacity = op;
  mat.color.set(cor);
  // direção do sol: de (-13, 7.2, 4.5) para (0, 0.4, 0)
  const ang = Math.atan2(6.8, 13);
  return (
    <group position={[-S5.x, JY, z]} rotation={[0, Math.atan2(4.5, 13), 0]}>
      <group rotation={[0, 0, -ang]}>
        {[-0.7, -0.35, 0, 0.35, 0.7].map((d) => (
          <mesh key={d} position={[2.3, 0, d]} material={mat} renderOrder={4}>
            <planeGeometry args={[4.6, 1.5]} />
          </mesh>
        ))}
      </group>
    </group>
  );
};
export const Relogio: React.FC<{ p: V3; hora?: number }> = ({ p, hora = 5.05 }) => (
  <group position={p}>
    <mesh rotation={[Math.PI / 2, 0, 0]} material={M("#2a2a2e", 0.5)} castShadow>
      <cylinderGeometry args={[0.2, 0.2, 0.05, 32]} />
    </mesh>
    <mesh position={[0, 0, 0.027]} material={M("#fbfaf4", 0.7)}>
      <circleGeometry args={[0.178, 32]} />
    </mesh>
    {Array.from({ length: 12 }, (_, i) => (
      <mesh key={i} position={[Math.sin((i * Math.PI) / 6) * 0.15, Math.cos((i * Math.PI) / 6) * 0.15, 0.03]} rotation={[0, 0, (-i * Math.PI) / 6]} material={M("#22242a")}>
        <planeGeometry args={[i % 3 ? 0.008 : 0.014, 0.025]} />
      </mesh>
    ))}
    <mesh position={[Math.sin((hora * Math.PI) / 6) * 0.045, Math.cos((hora * Math.PI) / 6) * 0.045, 0.032]} rotation={[0, 0, (-hora * Math.PI) / 6]} material={M("#22242a")}>
      <planeGeometry args={[0.016, 0.1]} />
    </mesh>
    <mesh position={[Math.sin((hora % 1) * Math.PI * 2) * 0.06, Math.cos((hora % 1) * Math.PI * 2) * 0.06, 0.034]} rotation={[0, 0, -(hora % 1) * Math.PI * 2]} material={M("#c83a2a")}>
      <planeGeometry args={[0.01, 0.14]} />
    </mesh>
  </group>
);
export const MESA_PROF: V3 = [2.55, 0, -3.1];
const MesaProf: React.FC = () => (
  <group position={MESA_PROF}>
    <mesh position={[0, 0.76, 0]} material={M("#9a6636", 0.5)} castShadow receiveShadow>
      <boxGeometry args={[1.5, 0.05, 0.7]} />
    </mesh>
    <mesh position={[0, 0.45, 0.3]} material={M("#7a4e28", 0.6)} castShadow receiveShadow>
      <boxGeometry args={[1.4, 0.58, 0.03]} />
    </mesh>
    {[-0.7, 0.7].map((x) => (
      <mesh key={x} position={[x, 0.38, 0]} material={M("#7a4e28", 0.6)} castShadow>
        <boxGeometry args={[0.06, 0.76, 0.64]} />
      </mesh>
    ))}
    {/* maçã, livros, globo */}
    <group position={[-0.58, 0.79, -0.12]}>
      {["#c8483a", "#2f6fc4", "#e8b030"].map((c, i) => (
        <mesh key={c} position={[i * 0.02, 0.025 + i * 0.05, 0]} rotation={[0, i * 0.2, 0]} material={M(c, 0.7)} castShadow>
          <boxGeometry args={[0.34, 0.045, 0.25]} />
        </mesh>
      ))}
      <mesh position={[0.02, 0.21, 0]} scale={[1, 0.92, 1]} material={M("#d8241e", 0.3)} castShadow>
        <sphereGeometry args={[0.06, 18, 14]} />
      </mesh>
      <mesh position={[0.025, 0.28, 0]} material={M("#4a2c18")}>
        <cylinderGeometry args={[0.005, 0.005, 0.05, 6]} />
      </mesh>
    </group>
    <group position={[0.62, 0.79, -0.12]}>
      <mesh position={[0, 0.02, 0]} material={M("#5a3a1e", 0.5)} castShadow>
        <cylinderGeometry args={[0.09, 0.11, 0.04, 20]} />
      </mesh>
      <mesh position={[0, 0.24, 0]} castShadow>
        <sphereGeometry args={[0.16, 24, 18]} />
        <meshStandardMaterial
          roughness={0.45}
          map={canvasTex("globo5", 256, 128, (ctx, w, h) => {
            ctx.fillStyle = "#3f8fd0";
            ctx.fillRect(0, 0, w, h);
            const r = rng(21);
            for (let i = 0; i < 26; i++) {
              ctx.fillStyle = ["#6ab04a", "#d8b45a", "#4f9a5a"][i % 3];
              ctx.beginPath();
              ctx.ellipse(r() * w, h * (0.2 + r() * 0.6), 8 + r() * 22, 6 + r() * 14, r() * 3, 0, 7);
              ctx.fill();
            }
          })}
        />
      </mesh>
    </group>
  </group>
);
export const PORTA: V3 = [S5.x, 0, 4.0];
const ParedeDireita: React.FC<{ mat: THREE.Material; porta: number }> = ({ mat, porta }) => {
  const L = S5.zt - S5.zf;
  const seg = (z0: number, z1: number, y0: number, y1: number) => (
    <mesh position={[S5.x + 0.05, (y0 + y1) / 2, (z0 + z1) / 2]} material={mat} receiveShadow>
      <boxGeometry
        args={[0.1, y1 - y0, z1 - z0]}
        onUpdate={(g) => {
          const p = g.getAttribute("position"),
            u = g.getAttribute("uv");
          for (let i = 0; i < p.count; i++) u.setXY(i, (p.getZ(i) + (z0 + z1) / 2 - S5.zf) / L, (p.getY(i) + (y0 + y1) / 2) / S5.h);
        }}
      />
    </mesh>
  );
  const pz = PORTA[2],
    pw = 1.15,
    ph = 2.2;
  return (
    <group>
      {seg(S5.zf, pz - pw / 2, 0, S5.h)}
      {seg(pz + pw / 2, S5.zt, 0, S5.h)}
      {seg(pz - pw / 2, pz + pw / 2, ph, S5.h)}
      {/* corredor claro atrás da porta */}
      <mesh position={[S5.x + 1.6, 1.4, pz]} rotation={[0, -Math.PI / 2, 0]}>
        <planeGeometry args={[4, 3]} />
        <meshBasicMaterial color={new THREE.Color("#ffd9a0").multiplyScalar(1.1)} toneMapped={false} />
      </mesh>
      {[-1, 1].map((s) => (
        <mesh key={s} position={[S5.x, ph / 2, pz + s * (pw / 2 + 0.03)]} material={M("#7a4e28", 0.6)} castShadow>
          <boxGeometry args={[0.16, ph + 0.06, 0.08]} />
        </mesh>
      ))}
      <mesh position={[S5.x, ph + 0.03, pz]} material={M("#7a4e28", 0.6)}>
        <boxGeometry args={[0.16, 0.08, pw + 0.14]} />
      </mesh>
      <group position={[S5.x, 0, pz - pw / 2]} rotation={[0, porta * 1.9, 0]}>
        <mesh position={[0, ph / 2, pw / 2]} material={M("#3f7f9a", 0.55)} castShadow receiveShadow>
          <boxGeometry args={[0.05, ph, pw]} />
        </mesh>
        <mesh position={[-0.03, 1.6, pw / 2]} rotation={[0, -Math.PI / 2, 0]}>
          <planeGeometry args={[0.36, 0.5]} />
          <meshBasicMaterial color="#ffe0b0" toneMapped={false} />
        </mesh>
        <mesh position={[-0.06, 1.02, pw - 0.12]} material={M("#d8b45a", 0.3, 0.8)} castShadow>
          <sphereGeometry args={[0.035, 14, 10]} />
        </mesh>
      </group>
      {/* mural de cortiça com desenhos */}
      <group position={[S5.x - 0.012, 1.95, 0.8]} rotation={[0, -Math.PI / 2, 0]}>
        <mesh material={M("#b8834a", 0.95)} receiveShadow>
          <planeGeometry args={[3.0, 1.25]} />
        </mesh>
        {[-0.64, 0.64].map((y) => (
          <mesh key={y} position={[0, y, 0.01]} material={M("#7a4e28", 0.6)}>
            <boxGeometry args={[3.08, 0.05, 0.04]} />
          </mesh>
        ))}
        {[-1.52, 1.52].map((x) => (
          <mesh key={x} position={[x, 0, 0.01]} material={M("#7a4e28", 0.6)}>
            <boxGeometry args={[0.05, 1.3, 0.04]} />
          </mesh>
        ))}
        {Array.from({ length: 10 }, (_, i) => (
          <group key={i} position={[-1.2 + (i % 5) * 0.6, i < 5 ? 0.3 : -0.3, 0.012]} rotation={[0, 0, Math.sin(i * 4.1) * 0.1]}>
            <mesh receiveShadow>
              <planeGeometry args={[0.4, 0.5]} />
              <meshStandardMaterial map={desenhoTex(i)} roughness={0.9} />
            </mesh>
            <mesh position={[0, 0.2, 0.01]} material={M(["#e8433a", "#2f8fd0", "#f2c12e"][i % 3], 0.4)}>
              <sphereGeometry args={[0.016, 10, 8]} />
            </mesh>
          </group>
        ))}
      </group>
      {/* cabides com mochilas fica por conta dos alunos */}
    </group>
  );
};
export const FOTO5: V3 = [-1.55, 1.95, S5.zt - 0.04];
// foto antiga da turma de 1986: um rosto foi apagado
const fotoTex = () =>
  canvasTex("foto1986", 1024, 720, (ctx, w, h) => {
    ctx.fillStyle = "#d8c39a";
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = "#b89c6c";
    ctx.fillRect(40, 40, w - 80, h - 150);
    ctx.fillStyle = "#8f7850";
    ctx.fillRect(40, h - 250, w - 80, 140);
    ctx.fillStyle = "#5f5236";
    ctx.fillRect(130, 70, w - 260, 150);
    const r = rng(5);
    for (let l = 0; l < 2; l++)
      for (let i = 0; i < 6; i++) {
        const x = 130 + i * 152 + (l ? 0 : 60),
          y = 250 + l * 150;
        if (l === 0 && i === 5) continue;
        const apagado = l === 1 && i === 3;
        const pele = ["#e2c496", "#a8845a", "#c8a878", "#8a6a48"][Math.floor(r() * 4)];
        ctx.fillStyle = "#efe2c0";
        ctx.fillRect(x - 44, y + 46, 88, 92);
        ctx.fillStyle = "#6a5a3c";
        ctx.fillRect(x - 30, y + 46, 12, 92);
        ctx.fillRect(x + 18, y + 46, 12, 92);
        ctx.fillStyle = pele;
        ctx.fillRect(x - 40, y - 38, 80, 80);
        ctx.fillStyle = ["#3a2c1a", "#5a4326", "#241a10"][Math.floor(r() * 3)];
        ctx.fillRect(x - 44, y - 52, 88, 28);
        ctx.fillStyle = "#2a2014";
        ctx.fillRect(x - 20, y - 6, 9, 14);
        ctx.fillRect(x + 11, y - 6, 9, 14);
        ctx.fillRect(x - 10, y + 20, 20, 4);
        if (apagado) {
          for (let q = 0; q < 46; q++) {
            ctx.strokeStyle = `rgba(250,250,245,${0.5 + r() * 0.5})`;
            ctx.lineWidth = 7 + r() * 9;
            ctx.beginPath();
            const a = x - 62 + r() * 124,
              b = y - 66 + r() * 124;
            ctx.moveTo(a, b);
            ctx.lineTo(a + 40 - r() * 80, b + 24 - r() * 48);
            ctx.stroke();
          }
        }
      }
    ctx.fillStyle = "#4a3c22";
    ctx.font = "62px Giz";
    ctx.textAlign = "center";
    ctx.fillText("Turma de 1986", w / 2, h - 48);
    ctx.fillStyle = "rgba(120,80,30,0.16)";
    ctx.fillRect(0, 0, w, h);
  });
const ParedeFundo: React.FC<{ mat: THREE.Material }> = ({ mat }) => (
  <group>
    <mesh position={[0, S5.h / 2, S5.zt]} rotation={[0, Math.PI, 0]} material={mat} receiveShadow>
      <planeGeometry args={[S5.x * 2 + 0.2, S5.h]} />
    </mesh>
    <group position={FOTO5} rotation={[0, Math.PI, 0]}>
      <mesh material={M("#4a2c18", 0.5)} castShadow position={[0, 0, -0.01]}>
        <boxGeometry args={[1.24, 0.9, 0.05]} />
      </mesh>
      <mesh position={[0, 0, 0.018]}>
        <planeGeometry args={[1.12, 0.79]} />
        <meshStandardMaterial map={fotoTex()} roughness={0.6} />
      </mesh>
    </group>
    {/* estante de livros */}
    <group position={[2.2, 0, S5.zt - 0.2]}>
      <mesh position={[0, 0.9, 0.12]} material={M("#6a4424", 0.7)} receiveShadow>
        <boxGeometry args={[2.2, 1.8, 0.04]} />
      </mesh>
      {[0.03, 0.6, 1.18, 1.78].map((y) => (
        <mesh key={y} position={[0, y, -0.02]} material={M("#8a5a30", 0.6)} castShadow receiveShadow>
          <boxGeometry args={[2.24, 0.045, 0.34]} />
        </mesh>
      ))}
      {[-1.1, 0, 1.1].map((x) => (
        <mesh key={x} position={[x, 0.9, -0.02]} material={M("#8a5a30", 0.6)} castShadow>
          <boxGeometry args={[0.045, 1.8, 0.34]} />
        </mesh>
      ))}
      <Livros />
    </group>
    {/* cartaz */}
    <group position={[0.35, 2.3, S5.zt - 0.02]} rotation={[0, Math.PI, 0.02]}>
      <mesh material={M("#fff4d8", 0.9)} receiveShadow>
        <planeGeometry args={[1.3, 0.62]} />
      </mesh>
      <Escrita texto="SILÊNCIO" p={[0, 0.02, 0.006]} alt={0.42} cor="#c83a2a" brilho={0.85} fonte="GizForma" />
    </group>
  </group>
);
const Livros: React.FC = () => {
  const l = useMemo(() => {
    const r = rng(44);
    const cores = ["#c8483a", "#2f6fc4", "#e8b030", "#3f9a5a", "#8a5ad8", "#e07a2a", "#f0e6d0", "#3a4a6a"];
    const por: Record<string, THREE.BufferGeometry[]> = {};
    for (const y of [0.055, 0.625, 1.205])
      for (const x0 of [-1.05, 0.05]) {
        let x = x0;
        while (x < x0 + 0.92) {
          const w = 0.03 + r() * 0.045,
            h = 0.28 + r() * 0.18;
          const c = cores[Math.floor(r() * cores.length)];
          (por[c] ??= []).push(caixa(w * 0.94, h, 0.2, [x + w / 2, y + h / 2, -0.04], 0.006, r() > 0.93 ? [0, 0, 0.12] : undefined));
          x += w;
          if (r() > 0.94) x += 0.12;
        }
      }
    return Object.entries(por).map(([c, g]) => [c, junta(g)] as const);
  }, []);
  return (
    <>
      {l.map(([c, g]) => (
        <mesh key={c} geometry={g} material={M(c, 0.75)} castShadow receiveShadow />
      ))}
    </>
  );
};
export const _s = { smooth };
