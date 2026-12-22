// Elenco do filme 2 "A Menina das Duas Sombras".
import * as THREE from "three";
import React from "react";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { mat, solid, six, tunicSide, sleeve, pants, noise, pesponto, faixaBordada, Paint, Spec } from "../bussola/Boneco";
import { matCabelo, cabeloCoque, barba } from "../bussola/lib/cabelo";
import { cabeloChiquinhas, cabeloCachos, cabeloTufo, cabeloAcendedor, bigode, cabeloLenco, cabeloCurto, barbaCurta, LACO_NARA } from "./cabelos";

const PELE = "#efc29a";

// ---------- pinturas ----------
function gola(ctx: CanvasRenderingContext2D, w: number, h: number, pele: string, cor: string) {
  ctx.fillStyle = pele;
  ctx.beginPath();
  ctx.moveTo(w * 0.38, 0);
  ctx.lineTo(w * 0.62, 0);
  ctx.lineTo(w * 0.5, h * 0.16);
  ctx.fill();
  ctx.fillStyle = cor;
  for (const s of [-1, 1]) {
    ctx.beginPath();
    ctx.moveTo(w * 0.5, h * 0.16);
    ctx.lineTo(w * (0.5 + s * 0.2), 0);
    ctx.lineTo(w * (0.5 + s * 0.3), h * 0.02);
    ctx.lineTo(w * (0.5 + s * 0.22), h * 0.16);
    ctx.closePath();
    ctx.fill();
  }
}
// Nara: vestido mostarda, avental verde com bolso de coração, gola branca
const naraFrente: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#e0a63a";
  ctx.fillRect(0, 0, w, h);
  noise(ctx, w, h, 201, 0.06);
  const g = ctx.createLinearGradient(0, 0, w, 0);
  g.addColorStop(0, "rgba(0,0,0,0.1)");
  g.addColorStop(0.5, "rgba(255,255,255,0.05)");
  g.addColorStop(1, "rgba(0,0,0,0.1)");
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, w, h);
  gola(ctx, w, h, PELE, "#fbf6ea");
  // avental
  ctx.fillStyle = "#5f8f4c";
  ctx.beginPath();
  ctx.moveTo(w * 0.26, h * 0.3);
  ctx.lineTo(w * 0.74, h * 0.3);
  ctx.lineTo(w * 0.8, h);
  ctx.lineTo(w * 0.2, h);
  ctx.closePath();
  ctx.fill();
  ctx.fillRect(w * 0.27, h * 0.06, w * 0.07, h * 0.26);
  ctx.fillRect(w * 0.66, h * 0.06, w * 0.07, h * 0.26);
  pesponto(ctx, w * 0.28, h * 0.33, w * 0.72, h * 0.33, "#d9efc4", 2);
  pesponto(ctx, w * 0.24, h * 0.62, w * 0.24, h * 0.98, "#d9efc4", 2);
  pesponto(ctx, w * 0.76, h * 0.62, w * 0.76, h * 0.98, "#d9efc4", 2);
  // bolso de coração
  ctx.fillStyle = "#d9584a";
  ctx.beginPath();
  const cx = w * 0.5,
    cy = h * 0.64,
    s = w * 0.07;
  ctx.moveTo(cx, cy + s * 1.2);
  ctx.bezierCurveTo(cx - s * 2, cy, cx - s * 1.2, cy - s * 1.4, cx, cy - s * 0.4);
  ctx.bezierCurveTo(cx + s * 1.2, cy - s * 1.4, cx + s * 2, cy, cx, cy + s * 1.2);
  ctx.fill();
  // babado na barra
  ctx.fillStyle = "#fbf6ea";
  for (let x = 0; x < w; x += 18) {
    ctx.beginPath();
    ctx.arc(x + 9, h * 0.99, 9, Math.PI, 0);
    ctx.fill();
  }
};
const naraLado: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#e0a63a";
  ctx.fillRect(0, 0, w, h);
  noise(ctx, w, h, 202, 0.06);
  ctx.fillStyle = "#5f8f4c";
  ctx.fillRect(0, h * 0.3, w * 0.12, h * 0.7);
  ctx.fillStyle = "#fbf6ea";
  for (let x = 0; x < w; x += 18) {
    ctx.beginPath();
    ctx.arc(x + 9, h * 0.99, 9, Math.PI, 0);
    ctx.fill();
  }
};
const naraManga: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#e0a63a";
  ctx.fillRect(0, 0, w, h * 0.42);
  noise(ctx, w, h * 0.42, 203, 0.06);
  ctx.fillStyle = "#fbf6ea";
  ctx.fillRect(0, h * 0.38, w, h * 0.05);
  ctx.fillStyle = PELE;
  ctx.fillRect(0, h * 0.43, w, h * 0.57);
};
const naraPerna: Paint = (ctx, w, h) => {
  // saia até o joelho, meia listrada, sapatinho
  ctx.fillStyle = "#e0a63a";
  ctx.fillRect(0, 0, w, h * 0.42);
  ctx.fillStyle = "#fbf6ea";
  ctx.fillRect(0, h * 0.4, w, h * 0.04);
  for (let y = h * 0.44, k = 0; y < h * 0.8; y += h * 0.06, k++) {
    ctx.fillStyle = k % 2 ? "#f3ece0" : "#c8463c";
    ctx.fillRect(0, y, w, h * 0.06);
  }
  ctx.fillStyle = "#4a2a1e";
  ctx.fillRect(0, h * 0.8, w, h * 0.2);
  ctx.fillStyle = "rgba(255,255,255,0.18)";
  ctx.fillRect(0, h * 0.8, w, 5);
};

// Caco: camisa branca de manga dobrada, colete marrom, bermuda azul, meião
const cacoFrente: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#f1ece0";
  ctx.fillRect(0, 0, w, h);
  noise(ctx, w, h, 211, 0.05);
  gola(ctx, w, h, "#b97a4e", "#ffffff");
  ctx.fillStyle = "#7a4a28";
  ctx.fillRect(0, h * 0.05, w * 0.36, h * 0.85);
  ctx.fillRect(w * 0.64, h * 0.05, w * 0.36, h * 0.85);
  pesponto(ctx, w * 0.34, h * 0.08, w * 0.34, h * 0.88, "#d9b48a", 2);
  pesponto(ctx, w * 0.66, h * 0.08, w * 0.66, h * 0.88, "#d9b48a", 2);
  for (const y of [0.4, 0.55, 0.7]) {
    ctx.fillStyle = "#e8c070";
    ctx.beginPath();
    ctx.arc(w * 0.3, h * y, w * 0.022, 0, 7);
    ctx.fill();
  }
  ctx.fillStyle = "#5b3a22";
  ctx.fillRect(w * 0.08, h * 0.5, w * 0.18, h * 0.1);
  ctx.fillStyle = "#355a8a";
  ctx.fillRect(0, h * 0.9, w, h * 0.1);
};
const cacoLado: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#7a4a28";
  ctx.fillRect(0, 0, w, h);
  noise(ctx, w, h, 212, 0.06);
  ctx.fillStyle = "#355a8a";
  ctx.fillRect(0, h * 0.9, w, h * 0.1);
};
const cacoManga: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#f1ece0";
  ctx.fillRect(0, 0, w, h * 0.45);
  ctx.fillStyle = "#ddd5c4";
  ctx.fillRect(0, h * 0.38, w, h * 0.08);
  ctx.fillStyle = "#b97a4e";
  ctx.fillRect(0, h * 0.46, w, h * 0.54);
};
const cacoPerna: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#355a8a";
  ctx.fillRect(0, 0, w, h * 0.42);
  noise(ctx, w, h * 0.42, 213, 0.06);
  ctx.fillStyle = "#b97a4e";
  ctx.fillRect(0, h * 0.42, w, h * 0.16);
  ctx.fillStyle = "#e9e4d8";
  ctx.fillRect(0, h * 0.58, w, h * 0.16);
  ctx.fillStyle = "#3f7a4a";
  ctx.fillRect(0, h * 0.6, w, h * 0.025);
  ctx.fillStyle = "#3b2618";
  ctx.fillRect(0, h * 0.74, w, h * 0.26);
};

// Juca: camiseta amarela listrada e macacão azul
const jucaFrente: Paint = (ctx, w, h) => {
  for (let y = 0, k = 0; y < h; y += h * 0.1, k++) {
    ctx.fillStyle = k % 2 ? "#f2cf55" : "#e9b93a";
    ctx.fillRect(0, y, w, h * 0.1);
  }
  ctx.fillStyle = "#3f6fae";
  ctx.fillRect(w * 0.22, h * 0.38, w * 0.56, h * 0.62);
  ctx.fillRect(w * 0.24, 0, w * 0.1, h * 0.4);
  ctx.fillRect(w * 0.66, 0, w * 0.1, h * 0.4);
  for (const x of [0.29, 0.71]) {
    ctx.fillStyle = "#e8c070";
    ctx.beginPath();
    ctx.arc(w * x, h * 0.42, w * 0.03, 0, 7);
    ctx.fill();
  }
  ctx.strokeStyle = "rgba(255,255,255,0.45)";
  ctx.lineWidth = 3;
  ctx.setLineDash([7, 5]);
  ctx.strokeRect(w * 0.38, h * 0.55, w * 0.24, h * 0.18);
  ctx.setLineDash([]);
};
const jucaLado: Paint = (ctx, w, h) => {
  for (let y = 0, k = 0; y < h; y += h * 0.1, k++) {
    ctx.fillStyle = k % 2 ? "#f2cf55" : "#e9b93a";
    ctx.fillRect(0, y, w, h * 0.1);
  }
  ctx.fillStyle = "#3f6fae";
  ctx.fillRect(0, h * 0.38, w, h * 0.62);
};
const jucaManga: Paint = (ctx, w, h) => {
  for (let y = 0, k = 0; y < h * 0.4; y += h * 0.1, k++) {
    ctx.fillStyle = k % 2 ? "#f2cf55" : "#e9b93a";
    ctx.fillRect(0, y, w, h * 0.1);
  }
  ctx.fillStyle = PELE;
  ctx.fillRect(0, h * 0.4, w, h * 0.6);
};

// Acendedor: sobrecasaca azul-noite comprida, botões de latão, colete cinza, gravata vermelha
const acFrente: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#262b40";
  ctx.fillRect(0, 0, w, h);
  noise(ctx, w, h, 221, 0.08);
  ctx.fillStyle = "#6b6f7c";
  ctx.beginPath();
  ctx.moveTo(w * 0.32, 0);
  ctx.lineTo(w * 0.68, 0);
  ctx.lineTo(w * 0.6, h);
  ctx.lineTo(w * 0.4, h);
  ctx.fill();
  ctx.fillStyle = "#f3eee4";
  ctx.beginPath();
  ctx.moveTo(w * 0.4, 0);
  ctx.lineTo(w * 0.6, 0);
  ctx.lineTo(w * 0.5, h * 0.22);
  ctx.fill();
  ctx.fillStyle = "#9b2a2a";
  ctx.beginPath();
  ctx.moveTo(w * 0.46, h * 0.04);
  ctx.lineTo(w * 0.54, h * 0.04);
  ctx.lineTo(w * 0.52, h * 0.3);
  ctx.lineTo(w * 0.5, h * 0.33);
  ctx.lineTo(w * 0.48, h * 0.3);
  ctx.fill();
  // lapelas
  ctx.fillStyle = "#1a1e30";
  for (const s of [-1, 1]) {
    ctx.beginPath();
    ctx.moveTo(w * (0.5 + s * 0.18), 0);
    ctx.lineTo(w * (0.5 + s * 0.3), 0);
    ctx.lineTo(w * (0.5 + s * 0.12), h * 0.5);
    ctx.closePath();
    ctx.fill();
  }
  for (const y of [0.42, 0.56, 0.7, 0.84])
    for (const s of [-1, 1]) {
      ctx.fillStyle = "#d8b45a";
      ctx.beginPath();
      ctx.arc(w * (0.5 + s * 0.17), h * y, w * 0.022, 0, 7);
      ctx.fill();
    }
  // corrente do relógio
  ctx.strokeStyle = "#d8b45a";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(w * 0.44, h * 0.62);
  ctx.quadraticCurveTo(w * 0.36, h * 0.72, w * 0.27, h * 0.64);
  ctx.stroke();
};
const acLado: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#262b40";
  ctx.fillRect(0, 0, w, h);
  noise(ctx, w, h, 222, 0.08);
};
const acManga: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#262b40";
  ctx.fillRect(0, 0, w, h);
  noise(ctx, w, h, 223, 0.08);
  ctx.fillStyle = "#1a1e30";
  ctx.fillRect(0, h * 0.7, w, h * 0.12);
  ctx.fillStyle = "#e9e2d2";
  ctx.fillRect(0, h * 0.82, w, h * 0.03);
  ctx.fillStyle = "#26221f";
  ctx.fillRect(0, h * 0.85, w, h * 0.15); // luva escura
};
const acPerna: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#4b4e58";
  ctx.fillRect(0, 0, w, h);
  ctx.strokeStyle = "rgba(0,0,0,0.25)";
  ctx.lineWidth = 3;
  for (let x = 10; x < w; x += 28) {
    ctx.beginPath();
    ctx.moveTo(x, 0);
    ctx.lineTo(x, h * 0.8);
    ctx.stroke();
  }
  ctx.fillStyle = "#151414";
  ctx.fillRect(0, h * 0.8, w, h * 0.2);
  ctx.fillStyle = "rgba(255,255,255,0.2)";
  ctx.fillRect(0, h * 0.8, w, 4);
};

// mãe: vestido vinho com avental claro; pai: camisa xadrez e suspensório
const maeFrente: Paint = (ctx, w, h) => {
  ctx.fillStyle = "#8a3a46";
  ctx.fillRect(0, 0, w, h);
  noise(ctx, w, h, 231, 0.06);
  gola(ctx, w, h, PELE, "#f4ead6");
  ctx.fillStyle = "#efe4cc";
  ctx.fillRect(w * 0.22, h * 0.34, w * 0.56, h * 0.66);
  ctx.fillRect(w * 0.24, 0, w * 0.06, h * 0.36);
  ctx.fillRect(w * 0.7, 0, w * 0.06, h * 0.36);
  ctx.strokeStyle = "#cbbd9f";
  ctx.lineWidth = 3;
  ctx.strokeRect(w * 0.36, h * 0.6, w * 0.28, h * 0.16);
  faixaBordada(ctx, h * 0.92, w, h * 0.08, "#6a2a34", "#f4ead6");
};
const xadrez =
  (a: string, b: string): Paint =>
  (ctx, w, h) => {
    ctx.fillStyle = a;
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = b;
    for (let x = 0; x < w; x += 64) ctx.fillRect(x, 0, 22, h);
    ctx.globalAlpha = 0.6;
    for (let y = 0; y < h; y += 64) ctx.fillRect(0, y, w, 22);
    ctx.globalAlpha = 1;
  };
const paiFrente: Paint = (ctx, w, h) => {
  xadrez("#4f6f9a", "#2f4a70")(ctx, w, h);
  gola(ctx, w, h, "#d99a68", "#3a5a84");
  ctx.fillStyle = "#5b3a22";
  ctx.fillRect(w * 0.24, 0, w * 0.08, h);
  ctx.fillRect(w * 0.68, 0, w * 0.08, h);
  ctx.fillStyle = "#4a3a2a";
  ctx.fillRect(0, h * 0.88, w, h * 0.12);
};

// ---------- acessórios ----------
const latao = new THREE.MeshStandardMaterial({ color: "#c9a04a", metalness: 0.8, roughness: 0.3 });
const vidroOculos = new THREE.MeshStandardMaterial({ color: "#9fd8e8", metalness: 0.1, roughness: 0.05, transparent: true, opacity: 0.7, emissive: new THREE.Color("#3a7d90"), emissiveIntensity: 0.25 });
const couro = new THREE.MeshStandardMaterial({ color: "#4a2e1c", roughness: 0.8 });
// óculos de aviador na testa (coordenadas da cabeça)
const Oculos: React.FC = () => (
  <group position={[0, 0.5, 0]}>
    {/* tira em volta da cabeça */}
    <mesh position={[0, 0, -0.69]} material={couro}>
      <boxGeometry args={[1.4, 0.14, 0.06]} />
    </mesh>
    {[-1, 1].map((s) => (
      <mesh key={s} position={[s * 0.69, 0, 0]} material={couro}>
        <boxGeometry args={[0.06, 0.14, 1.4]} />
      </mesh>
    ))}
    {[-1, 1].map((s) => (
      <group key={`l${s}`} position={[s * 0.26, 0.06, 0.72]} rotation={[-0.35, 0, 0]}>
        <mesh rotation={[Math.PI / 2, 0, 0]} material={latao} castShadow>
          <cylinderGeometry args={[0.2, 0.22, 0.14, 18]} />
        </mesh>
        <mesh position={[0, 0, 0.075]} material={vidroOculos}>
          <circleGeometry args={[0.16, 18]} />
        </mesh>
      </group>
    ))}
    <mesh position={[0, 0.06, 0.74]} material={couro}>
      <boxGeometry args={[0.16, 0.08, 0.08]} />
    </mesh>
  </group>
);
// elásticos das maria-chiquinhas
const elastico = new THREE.MeshStandardMaterial({ color: "#e84a6a", roughness: 0.5 });
const Lacos: React.FC = () => (
  <>
    {[-1, 1].map((s) => {
      const L = LACO_NARA(s);
      return (
        <group key={s} position={[L.x + s * 0.06, L.y, L.z]} rotation={[0, 0, Math.PI / 2]}>
          <mesh material={elastico} castShadow>
            <torusGeometry args={[0.15, 0.07, 10, 18]} />
          </mesh>
          <mesh position={[0, 0, 0.16]} material={elastico}>
            <sphereGeometry args={[0.08, 10, 8]} />
          </mesh>
        </group>
      );
    })}
  </>
);
// cartola
const cartolaMat = new THREE.MeshStandardMaterial({ color: "#1b1c24", roughness: 0.55, metalness: 0.1 });
const faixaCartola = new THREE.MeshStandardMaterial({ color: "#6a1e22", roughness: 0.6 });
const Cartola: React.FC = () => (
  <group position={[0, 0.6, -0.02]} rotation={[-0.06, 0, 0.05]}>
    <mesh position={[0, 0.03, 0]} material={cartolaMat} castShadow>
      <cylinderGeometry args={[1.02, 1.02, 0.07, 28]} />
    </mesh>
    <mesh position={[0, 0.68, 0]} material={cartolaMat} castShadow>
      <cylinderGeometry args={[0.64, 0.58, 1.3, 28]} />
    </mesh>
    <mesh position={[0, 0.22, 0]} material={faixaCartola}>
      <cylinderGeometry args={[0.615, 0.615, 0.24, 28]} />
    </mesh>
  </group>
);
// lenço da mãe (estampado) com nó atrás
function lencoMaeTex() {
  const c = document.createElement("canvas");
  c.width = c.height = 256;
  const ctx = c.getContext("2d")!;
  ctx.fillStyle = "#d4683f";
  ctx.fillRect(0, 0, 256, 256);
  ctx.fillStyle = "#f6e2b8";
  for (let x = 16; x < 256; x += 40)
    for (let y = 16; y < 256; y += 40) {
      ctx.beginPath();
      ctx.arc(x + ((y / 40) % 2) * 20, y, 6, 0, 7);
      ctx.fill();
    }
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}
let _lm: THREE.MeshStandardMaterial | null = null;
const lencoMae = () => (_lm ??= new THREE.MeshStandardMaterial({ map: lencoMaeTex(), roughness: 0.8 }));
const geoLenco = new RoundedBoxGeometry(1.4, 0.34, 1.38, 4, 0.15);
const geoLencoNuca = new RoundedBoxGeometry(1.36, 0.62, 0.16, 3, 0.07);
const LencoMae: React.FC = () => (
  <group>
    <mesh position={[0, 0.5, -0.08]} material={lencoMae()} geometry={geoLenco} castShadow />
    <mesh position={[0, 0.2, -0.66]} material={lencoMae()} geometry={geoLencoNuca} castShadow />
    <mesh position={[0.1, 0.42, -0.84]} rotation={[0, 0, 0.6]} material={lencoMae()} castShadow>
      <boxGeometry args={[0.28, 0.22, 0.2]} />
    </mesh>
    <mesh position={[0.22, 0.12, -0.82]} rotation={[0.2, 0, -0.3]} material={lencoMae()} castShadow>
      <boxGeometry args={[0.18, 0.5, 0.06]} />
    </mesh>
  </group>
);
// abas da sobrecasaca (coordenadas do tronco: cintura = 0)
const Abas: React.FC = () => {
  const m = mat("ac-aba", acLado);
  return (
    <group>
      <mesh position={[0, -0.85, -0.42]} material={m} castShadow>
        <boxGeometry args={[1.9, 1.7, 0.16]} />
      </mesh>
      {[-1, 1].map((s) => (
        <mesh key={s} position={[s * 0.92, -0.75, 0.05]} rotation={[0, 0, s * 0.05]} material={m} castShadow>
          <boxGeometry args={[0.16, 1.5, 0.9]} />
        </mesh>
      ))}
    </group>
  );
};
// xale da avó
const Xale: React.FC = () => (
  <group>
    <mesh position={[0, 1.7, 0]}>
      <boxGeometry args={[2.16, 0.6, 1.16]} />
      <meshStandardMaterial color="#8a6a9c" roughness={0.9} />
    </mesh>
    <mesh position={[0, 1.25, 0.58]} rotation={[0, 0, Math.PI / 4]}>
      <boxGeometry args={[0.7, 0.7, 0.06]} />
      <meshStandardMaterial color="#8a6a9c" roughness={0.9} />
    </mesh>
  </group>
);
const OculosAvo: React.FC = () => (
  <group position={[0, 0.06, 0.66]}>
    {[-1, 1].map((s) => (
      <mesh key={s} position={[s * 0.27, 0, 0]}>
        <torusGeometry args={[0.15, 0.025, 6, 16]} />
        <meshStandardMaterial color="#3a2a1e" />
      </mesh>
    ))}
    <mesh>
      <boxGeometry args={[0.14, 0.03, 0.03]} />
      <meshStandardMaterial color="#3a2a1e" />
    </mesh>
  </group>
);

// ---------- montagem ----------
type Roupa = { frente: Paint; lado: Paint; manga: Paint; perna: Paint; topo: string; base: string; pele: string };
function corpo(k: string, r: Roupa): Omit<Spec, "nome" | "cabelo"> {
  const f = mat(`${k}-tf`, r.frente);
  const l = mat(`${k}-ts`, r.lado);
  const a = mat(`${k}-arm`, r.manga);
  const p = mat(`${k}-leg`, r.perna);
  return {
    pele: r.pele,
    tronco: six(l, solid(r.topo), solid(r.base), f, l),
    braco: six(a, solid(r.topo), solid(r.pele), a, a),
    perna: six(p, solid(r.base), solid("#2a1d14"), p, p),
  };
}
const mesh = (g: THREE.BufferGeometry) => <mesh geometry={g} material={matCabelo()} castShadow receiveShadow />;

let _e: Record<string, Spec> | null = null;
export function elenco2(): Record<string, Spec> {
  if (_e) return _e;
  const narac = cabeloChiquinhas(7, { base: "#7a2e1a", ponta: "#cf6d3e" });
  const nara: Spec = {
    nome: "nara",
    ...corpo("nara", { frente: naraFrente, lado: naraLado, manga: naraManga, perna: naraPerna, topo: "#e0a63a", base: "#e0a63a", pele: PELE }),
    cabelo: () => (
      <group>
        {mesh(narac)}
        <Lacos />
      </group>
    ),
  };
  const cacoc = cabeloCachos(11, { base: "#141012", ponta: "#3a2e30" });
  const caco: Spec = {
    nome: "caco",
    ...corpo("caco", { frente: cacoFrente, lado: cacoLado, manga: cacoManga, perna: cacoPerna, topo: "#7a4a28", base: "#355a8a", pele: "#b97a4e" }),
    cabelo: () => (
      <group>
        {mesh(cacoc)}
        <Oculos />
      </group>
    ),
  };
  const jucac = cabeloTufo(5, { base: "#8a3a1e", ponta: "#dc8a52" });
  const juca: Spec = {
    nome: "juca",
    ...corpo("juca", { frente: jucaFrente, lado: jucaLado, manga: jucaManga, perna: pants("#3f6fae", "#5a3a26", 0.22), topo: "#3f6fae", base: "#3f6fae", pele: PELE }),
    cabelo: () => mesh(jucac),
  };
  const acc = cabeloAcendedor(3, { base: "#8e8d93", ponta: "#d6d4d8" });
  const acb = bigode(3, { base: "#9a99a0", ponta: "#e4e2e6" });
  const acendedor: Spec = {
    nome: "acendedor",
    ...corpo("acendedor", { frente: acFrente, lado: acLado, manga: acManga, perna: acPerna, topo: "#262b40", base: "#4b4e58", pele: "#e7c4a6" }),
    cabelo: () => (
      <group>
        {mesh(acc)}
        {mesh(acb)}
        <Cartola />
      </group>
    ),
    acessorioTronco: <Abas />,
  };
  // braço com luva escura
  acendedor.braco = six(mat("acendedor-arm", acManga), solid("#262b40"), solid("#26221f"), mat("acendedor-arm", acManga), mat("acendedor-arm", acManga));
  const maec = cabeloLenco(9, { base: "#5a2a18", ponta: "#9a5a32" });
  const mae: Spec = {
    nome: "mae",
    ...corpo("mae", { frente: maeFrente, lado: tunicSide("#8a3a46", "#6a2a34", "#8a3a46"), manga: sleeve("#8a3a46", "#6a2a34"), perna: pants("#8a3a46", "#3a2a1e", 0.15), topo: "#8a3a46", base: "#8a3a46", pele: PELE }),
    cabelo: () => (
      <group>
        {mesh(maec)}
        <LencoMae />
      </group>
    ),
  };
  const paic = cabeloCurto(13, { base: "#3a1e12", ponta: "#6a3a22" });
  const paib = barbaCurta(13, { base: "#3a1e12", ponta: "#5a3220" });
  const pai: Spec = {
    nome: "pai",
    ...corpo("pai", { frente: paiFrente, lado: xadrez("#4f6f9a", "#2f4a70"), manga: sleeve("#4f6f9a", "#2f4a70"), perna: pants("#5b4632", "#33241a", 0.25), topo: "#4f6f9a", base: "#5b4632", pele: "#d99a68" }),
    cabelo: () => (
      <group>
        {mesh(paic)}
        {mesh(paib)}
      </group>
    ),
  };
  const avoc = cabeloCoque(17, { base: "#cfcac4", ponta: "#f4f2ee" });
  const avo: Spec = {
    nome: "avo",
    ...corpo("avo", { frente: maeFrente, lado: tunicSide("#5a6a8a", "#3a4a6a", "#5a6a8a"), manga: sleeve("#5a6a8a", "#3a4a6a"), perna: pants("#5a6a8a", "#2a2220", 0.15), topo: "#5a6a8a", base: "#5a6a8a", pele: "#a8693f" }),
    cabelo: () => (
      <group>
        {mesh(avoc)}
        <OculosAvo />
      </group>
    ),
    acessorioTronco: <Xale />,
  };
  const ferc = cabeloCurto(19, { base: "#1b1b1b", ponta: "#3a3a3a" });
  const ferb = barba(19, { base: "#1b1b1b", ponta: "#4a4040" });
  const ferreiro: Spec = {
    nome: "ferreiro",
    ...corpo("ferreiro", {
      frente: (ctx, w, h) => {
        ctx.fillStyle = "#7a5a3a";
        ctx.fillRect(0, 0, w, h);
        ctx.fillStyle = "#3a2a1e";
        ctx.fillRect(w * 0.2, h * 0.1, w * 0.6, h * 0.9);
        noise(ctx, w, h, 241, 0.08);
      },
      lado: tunicSide("#7a5a3a", "#5a3a22", "#7a5a3a"),
      manga: sleeve("#7a5a3a", "#5a3a22", 0.5, "#c78456"),
      perna: pants("#3a3a42", "#2a1d14", 0.25),
      topo: "#7a5a3a",
      base: "#3a3a42",
      pele: "#c78456",
    }),
    cabelo: () => (
      <group>
        {mesh(ferc)}
        {mesh(ferb)}
      </group>
    ),
  };
  _e = { nara, caco, juca, acendedor, mae, pai, avo, ferreiro };
  return _e;
}
