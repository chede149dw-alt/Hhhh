import React, { useLayoutEffect, useMemo, useRef } from "react";
import * as THREE from "three";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import { PosFX, Ceu } from "./posfx";
import {
  AbsoluteFill,
  Audio,
  Easing,
  interpolate,
  random,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { loadFont } from "@remotion/fonts";
import PALAVRAS from "./palavras.json";

// Episódio 1 — "O Escolhido". Série original em blocos (personagens Beto e Lúmen).
// Estilo: narração 1ª pessoa, legenda palavra a palavra, cortes rápidos,
// floresta de outono com névoa e raios de luz, profundidade de campo e brilho.

export const EP1_FRAMES = 615;
const FPS = 30;
const POP = "Poppins";
loadFont({ family: POP, url: staticFile("fonts/poppins-latin-800-normal.woff2"), weight: "800" });
loadFont({ family: POP, url: staticFile("fonts/poppins-latin-700-normal.woff2"), weight: "700" });

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const suave = Easing.bezier(0.45, 0, 0.55, 1);
const saida = Easing.bezier(0.22, 1, 0.36, 1);
const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
const faixa = (f: number, a: number, b: number, ease = suave) => interpolate(f, [a, b], [0, 1], { ...clamp, easing: ease });
type V3 = [number, number, number];

// ======================= Texturas =======================
const nearest = (t: THREE.Texture) => {
  t.magFilter = THREE.NearestFilter;
  t.minFilter = THREE.NearestFilter;
  t.colorSpace = THREE.SRGBColorSpace;
  t.needsUpdate = true;
  return t;
};

// Desenha uma textura pixelada n×n; fn devolve a cor de cada pixel (y=0 em cima).
const pix = (n: number, fn: (x: number, y: number) => string | null) => {
  const c = document.createElement("canvas");
  c.width = n;
  c.height = n;
  const g = c.getContext("2d")!;
  for (let y = 0; y < n; y++)
    for (let x = 0; x < n; x++) {
      const cor = fn(x, y);
      if (!cor) continue;
      g.fillStyle = cor;
      g.fillRect(x, y, 1, 1);
    }
  return nearest(new THREE.CanvasTexture(c));
};

const escolhe = (seed: string, cores: string[]) => cores[Math.floor(random(seed) * cores.length)];
// Cor sólida com leve ruído de pixel (dá o "toque de bloco" às roupas).
const ruido = (seed: string, base: string, var_ = 0.06) =>
  pix(8, (x, y) => {
    const c = new THREE.Color(base);
    const k = 1 + (random(`${seed}${x},${y}`) - 0.5) * var_ * 2;
    return `#${c.multiplyScalar(k).getHexString()}`;
  });

// ---------- Rostos 16×16 (frente da cabeça) ----------
type Expr = "normal" | "esq" | "dir" | "susto" | "pisca" | "foco";
const SKIN_B = "#E2AA82";
const CAB_B = "#3B2416";

const rostoBeto = (e: Expr) =>
  pix(16, (x, y) => {
    // cabelo
    if (y < 3) return CAB_B;
    if (y < 5 && (x < 2 || x > 13 || (x >= 3 && x <= 8 && y === 3) || (x >= 4 && x <= 6 && y === 4))) return CAB_B;
    if (y === 3 && x > 8 && x < 12) return CAB_B;
    // sobrancelhas
    const sobY = e === "susto" ? 5 : 6;
    if (y === sobY && ((x >= 3 && x <= 6) || (x >= 9 && x <= 12))) return "#2A170C";
    // olhos (8–10)
    const oy0 = 7;
    const fechado = e === "pisca";
    const olho = (cx: number) => {
      if (fechado) return y === 9 && x >= cx && x <= cx + 3 ? "#2A170C" : null;
      if (y < oy0 || y > 10 || x < cx || x > cx + 3) return null;
      const desloc = e === "esq" ? 0 : e === "dir" ? 2 : 1;
      const pupila = e === "susto" ? x === cx + 1 + (desloc > 1 ? 1 : 0) && y >= 8 && y <= 9 : x >= cx + desloc && x <= cx + desloc + 1 && y >= 8;
      if (pupila) return y === 8 && x === cx + desloc ? "#FFFFFF" : "#2B4A6B";
      if (y === oy0) return "#2A170C"; // pálpebra
      return "#FFFFFF";
    };
    const o = olho(3) ?? olho(9);
    if (o) return o;
    // nariz e bochecha
    if (y === 11 && (x === 7 || x === 8)) return "#C98E66";
    if (y === 11 && (x === 2 || x === 13)) return "#E89A86";
    // boca
    if (e === "susto") {
      if (y >= 12 && y <= 14 && x >= 7 && x <= 8) return y === 12 ? "#6B2E22" : "#3A1410";
    } else if (y === 13 && x >= 6 && x <= 9) return "#7A3A2C";
    return x % 5 === 0 && y % 4 === 1 ? "#DDA27A" : SKIN_B;
  });

const SKIN_L = "#F4E2D8";
const CAB_L = "#D8D0F2";
const rostoLumen = (glow: boolean) =>
  pix(16, (x, y) => {
    if (y < 4) return y === 3 && x % 3 === 0 ? "#BDB2E6" : CAB_L;
    if (y < 6 && (x < 3 || x > 12 || (x >= 5 && x <= 7))) return CAB_L;
    // olhos grandes estilo anime (6–11)
    const olho = (cx: number) => {
      if (y < 6 || y > 11 || x < cx || x > cx + 3) return null;
      if (y === 6) return "#3A2A4A"; // cílio
      if (glow) return y >= 8 && x >= cx + 1 && x <= cx + 2 ? (y === 8 && x === cx + 1 ? "#FFFFFF" : "#FFC24A") : x === cx || x === cx + 3 ? "#FFFFFF" : y > 9 ? "#E0A030" : "#FFFFFF";
      if (x === cx || x === cx + 3) return y === 7 ? "#3A2A4A" : "#FFFFFF";
      if (y === 7 || y === 8) return y === 7 && x === cx + 1 ? "#FFFFFF" : "#C9871E";
      return y === 11 ? "#FFFFFF" : "#F0B23A";
    };
    const o = olho(2) ?? olho(10);
    if (o) return o;
    if (y === 10 && (x === 1 || x === 14)) return "#F2A9B0";
    if (y === 13 && x >= 7 && x <= 8) return "#D8737E";
    return SKIN_L;
  });
// Só os pixels da íris (para o brilho dos olhos via emissive).
const brilhoLumen = pix(16, (x, y) => {
  const iris = (cx: number) => y >= 8 && y <= 10 && x >= cx + 1 && x <= cx + 2;
  return iris(2) || iris(10) ? "#FFFFFF" : "#000000";
});

// Lados/topo/trás da cabeça: cabelo em cima + pele.
const ladoCabeca = (cab: string, pele: string, alturaCab: number) => pix(8, (x, y) => (y < alturaCab ? cab : pele));

// ---------- Blocos do cenário ----------
const usarTexturas = () =>
  useMemo(() => {
    const topo = pix(16, (x, y) => {
      const r = random(`gt${x},${y}`);
      // grama de outono com folhas caídas espalhadas
      if (random(`fol${Math.floor(x / 2)},${Math.floor(y / 2)}`) > 0.72) return escolhe(`fc${x}${y}`, ["#C2642A", "#D9822F", "#A84E22"]);
      return r > 0.5 ? "#6E7E36" : r > 0.2 ? "#5E6E2C" : "#7C8B3E";
    });
    const terra = pix(16, (x, y) => escolhe(`te${x},${y}`, ["#6B4A2E", "#5C3F27", "#7A5636", "#4E351F"]));
    const lado = pix(16, (x, y) => {
      const lim = 3 + Math.floor(random(`gl${x}`) * 2);
      return y < lim ? escolhe(`gs${x}${y}`, ["#6E7E36", "#5E6E2C"]) : escolhe(`ld${x},${y}`, ["#6B4A2E", "#5C3F27", "#7A5636"]);
    });
    const betula = pix(16, (x, y) => {
      const mancha = random(`bm${Math.floor(x / 3)},${Math.floor(y / 2)}`) > 0.8 && (x + y) % 5 !== 0;
      return mancha ? "#2B2B2B" : escolhe(`bt${x},${y}`, ["#EDE8DC", "#E2DCCD", "#F4F0E6"]);
    });
    const carvalho = pix(16, (x, y) => (x % 4 === 0 ? "#3B2A1A" : escolhe(`cv${x},${y}`, ["#5A4128", "#4E3822", "#654A2E"])));
    const folha = pix(16, (x, y) =>
      random(`fb${x},${y}`) > 0.86 ? "#5A2E12" : escolhe(`fo${x},${y}`, ["#E07A28", "#C9611F", "#F0943A", "#B4501A", "#E8A03C"]),
    );
    const L = (map: THREE.Texture) => new THREE.MeshStandardMaterial({ map, roughness: 0.95, metalness: 0 });
    const ladoM = L(lado);
    return {
      grama: [ladoM, ladoM, L(topo), L(terra), ladoM, ladoM],
      betula: L(betula),
      carvalho: L(carvalho),
      folha: L(folha),
    };
  }, []);

// InstancedMesh simples para muitos blocos iguais.
const Blocos: React.FC<{ pos: V3[]; material: THREE.Material | THREE.Material[]; escala?: V3 }> = ({ pos, material, escala = [1, 1, 1] }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  const geo = useMemo(() => new THREE.BoxGeometry(1, 1, 1), []);
  useLayoutEffect(() => {
    const m = new THREE.Matrix4();
    pos.forEach((p, i) => {
      m.compose(new THREE.Vector3(...p), new THREE.Quaternion(), new THREE.Vector3(...escala));
      ref.current!.setMatrixAt(i, m);
    });
    ref.current!.instanceMatrix.needsUpdate = true;
  }, [pos, escala]);
  return <instancedMesh ref={ref} args={[geo, material as THREE.Material, pos.length]} castShadow receiveShadow />;
};

// ======================= Cenário =======================
const Floresta: React.FC = () => {
  const t = usarTexturas();
  const dados = useMemo(() => {
    const chao: V3[] = [];
    for (let x = -22; x <= 22; x++) for (let z = -16; z <= 30; z++) chao.push([x, -0.5 + (random(`h${x},${z}`) > 0.93 && (Math.abs(x) > 4 || z < -3 || z > 7) ? 1 : 0), z]);
    const betula: V3[] = [];
    const carvalho: V3[] = [];
    const folha: V3[] = [];
    // árvores em grade irregular, deixando a clareira (x∈[-3,3], z∈[-3,7]) livre
    for (let gx = -20; gx <= 20; gx += 4)
      for (let gz = -14; gz <= 28; gz += 4) {
        const x = gx + Math.floor(random(`ax${gx},${gz}`) * 3) - 1;
        const z = gz + Math.floor(random(`az${gx},${gz}`) * 3) - 1;
        if (Math.abs(x) < 4 && z > -5 && z < 9) continue;
        if (random(`sk${gx},${gz}`) > 0.8) continue;
        const ehBetula = random(`tp${gx},${gz}`) > 0.45;
        const h = 10 + Math.floor(random(`ah${gx},${gz}`) * 6);
        for (let y = 0; y < h; y++) (ehBetula ? betula : carvalho).push([x, y + 0.5, z]);
        // copa alta (fica quase toda fora do quadro, como teto laranja)
        for (let dx = -3; dx <= 3; dx++)
          for (let dz = -3; dz <= 3; dz++)
            for (let dy = -1; dy <= 2; dy++) {
              const r = Math.abs(dx) + Math.abs(dz) + Math.max(0, dy);
              if (r > 4 || random(`cp${x}${z}${dx}${dz}${dy}`) > 0.85) continue;
              folha.push([x + dx, h + dy + 0.5, z + dz]);
            }
      }
    // folhas baixas soltas (arbustos)
    for (let i = 0; i < 40; i++) {
      const x = Math.floor(random(`bx${i}`) * 40) - 20;
      const z = Math.floor(random(`bz${i}`) * 44) - 14;
      if (Math.abs(x) < 4 && z > -4 && z < 8) continue;
      folha.push([x, 0.5, z]);
    }
    return { chao, betula, carvalho, folha };
  }, []);
  return (
    <group>
      <Blocos pos={dados.chao} material={t.grama} />
      <Blocos pos={dados.betula} material={t.betula} />
      <Blocos pos={dados.carvalho} material={t.carvalho} />
      <Blocos pos={dados.folha} material={t.folha} />
    </group>
  );
};

// Raios de luz (god rays): planos aditivos com degradê vertical.
const texRaio = (() => {
  let tex: THREE.Texture | null = null;
  return () => {
    if (tex) return tex;
    const c = document.createElement("canvas");
    c.width = 64;
    c.height = 256;
    const g = c.getContext("2d")!;
    const gr = g.createLinearGradient(0, 0, 0, 256);
    gr.addColorStop(0, "rgba(255,220,160,0.9)");
    gr.addColorStop(0.7, "rgba(255,190,120,0.35)");
    gr.addColorStop(1, "rgba(255,190,120,0)");
    g.fillStyle = gr;
    g.fillRect(0, 0, 64, 256);
    const gx = g.createLinearGradient(0, 0, 64, 0);
    gx.addColorStop(0, "rgba(0,0,0,1)");
    gx.addColorStop(0.5, "rgba(0,0,0,0)");
    gx.addColorStop(1, "rgba(0,0,0,1)");
    g.globalCompositeOperation = "destination-out";
    g.fillStyle = gx;
    g.fillRect(0, 0, 64, 256);
    tex = new THREE.CanvasTexture(c);
    return tex;
  };
})();

const RaiosDeLuz: React.FC<{ f: number }> = ({ f }) => {
  const { camera } = useThree();
  const raios: [number, number, number][] = [[-6, -9, 2.2], [5, -12, 3], [-12, 4, 2.5], [10, 2, 2], [2, 18, 3.5], [-8, 22, 2.8], [14, 16, 2.2]];
  return (
    <group>
      {raios.map(([x, z, w], i) => (
        <mesh key={i} position={[x, 7, z]} rotation={[0, Math.atan2(camera.position.x - x, camera.position.z - z), -0.35]}>
          <planeGeometry args={[w, 22]} />
          <meshBasicMaterial map={texRaio()} transparent opacity={0.16 + 0.04 * Math.sin(f / 20 + i)} blending={THREE.AdditiveBlending} depthWrite={false} fog={false} />
        </mesh>
      ))}
    </group>
  );
};

// Folhas caindo.
const FolhasCaindo: React.FC<{ f: number }> = ({ f }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  const N = 220;
  const mat = useMemo(() => new THREE.MeshBasicMaterial({ color: "#E8822E", side: THREE.DoubleSide }), []);
  const geo = useMemo(() => new THREE.PlaneGeometry(0.09, 0.09), []);
  useLayoutEffect(() => {
    const m = new THREE.Matrix4();
    const q = new THREE.Quaternion();
    const e = new THREE.Euler();
    for (let i = 0; i < N; i++) {
      const H = 9;
      const y = ((random(`ly${i}`) * H - f * (0.012 + random(`lv${i}`) * 0.012)) % H + H) % H;
      const x = (random(`lx${i}`) - 0.5) * 16 + Math.sin(f / 25 + i) * 0.4;
      const z = (random(`lz${i}`) - 0.3) * 16;
      e.set(f * 0.05 + i, f * 0.07 + i * 2, 0);
      q.setFromEuler(e);
      m.compose(new THREE.Vector3(x, y, z), q, new THREE.Vector3(1, 1, 1));
      ref.current!.setMatrixAt(i, m);
      ref.current!.setColorAt(i, new THREE.Color(escolhe(`lc${i}`, ["#E8822E", "#C9611F", "#F2A23E", "#A84E22"])));
    }
    ref.current!.instanceMatrix.needsUpdate = true;
    if (ref.current!.instanceColor) ref.current!.instanceColor.needsUpdate = true;
  }, [f]);
  return <instancedMesh ref={ref} args={[geo, mat, N]} />;
};

// ======================= Personagens =======================
const S = 1 / 16;
type Pose = {
  pos: V3;
  rotY?: number;
  corpoX?: number; // inclina o tronco (deitar/sentar), pivô no quadril
  pernaE?: number;
  pernaD?: number;
  bracoE?: [number, number];
  bracoD?: [number, number];
  cabYaw?: number;
  cabPitch?: number;
};

const Caixa: React.FC<{ s: V3; p: V3; m: THREE.Material | THREE.Material[] }> = ({ s, p, m }) => (
  <mesh position={p} material={m as THREE.Material} castShadow receiveShadow>
    <boxGeometry args={s} />
  </mesh>
);

type Skin = {
  cabeca: THREE.Material[];
  tronco: THREE.Material;
  braco: THREE.Material;
  mao: THREE.Material;
  perna: THREE.Material;
  pe: THREE.Material;
  extra?: (pose: Pose) => React.ReactNode; // acessórios presos ao tronco
  cabeloTras?: THREE.Material;
  saia?: THREE.Material;
};

const Boneco: React.FC<{ pose: Pose; skin: Skin }> = ({ pose, skin }) => {
  const { pos, rotY = 0, corpoX = 0, pernaE = 0, pernaD = 0, bracoE = [0, 0], bracoD = [0, 0], cabYaw = 0, cabPitch = 0 } = pose;
  return (
    <group position={pos} rotation={[0, rotY, 0]}>
      {/* pernas — pivô no quadril (y = 12px) */}
      <group position={[0, 12 * S, 0]}>
        <group position={[-2 * S, 0, 0]} rotation={[pernaE, 0, 0]}>
          <Caixa s={[4 * S, 10 * S, 4 * S]} p={[0, -5 * S, 0]} m={skin.perna} />
          <Caixa s={[4.2 * S, 2 * S, 4.2 * S]} p={[0, -11 * S, 0]} m={skin.pe} />
        </group>
        <group position={[2 * S, 0, 0]} rotation={[pernaD, 0, 0]}>
          <Caixa s={[4 * S, 10 * S, 4 * S]} p={[0, -5 * S, 0]} m={skin.perna} />
          <Caixa s={[4.2 * S, 2 * S, 4.2 * S]} p={[0, -11 * S, 0]} m={skin.pe} />
        </group>
        {skin.saia && <Caixa s={[9 * S, 7 * S, 5.5 * S]} p={[0, -3 * S, 0]} m={skin.saia} />}
        {/* tronco e tudo acima — pivô no quadril */}
        <group rotation={[corpoX, 0, 0]}>
          <Caixa s={[8 * S, 12 * S, 4 * S]} p={[0, 6 * S, 0]} m={skin.tronco} />
          {skin.extra?.(pose)}
          <group position={[-6 * S, 11 * S, 0]} rotation={[bracoE[0], 0, bracoE[1]]}>
            <Caixa s={[4 * S, 9 * S, 4 * S]} p={[0, -3.5 * S, 0]} m={skin.braco} />
            <Caixa s={[3.9 * S, 3 * S, 3.9 * S]} p={[0, -9.5 * S, 0]} m={skin.mao} />
          </group>
          <group position={[6 * S, 11 * S, 0]} rotation={[bracoD[0], 0, bracoD[1]]}>
            <Caixa s={[4 * S, 9 * S, 4 * S]} p={[0, -3.5 * S, 0]} m={skin.braco} />
            <Caixa s={[3.9 * S, 3 * S, 3.9 * S]} p={[0, -9.5 * S, 0]} m={skin.mao} />
          </group>
          <group position={[0, 12 * S, 0]} rotation={[cabPitch, cabYaw, 0]}>
            <Caixa s={[8 * S, 8 * S, 8 * S]} p={[0, 4 * S, 0]} m={skin.cabeca} />
            {skin.cabeloTras && <Caixa s={[8.6 * S, 15 * S, 1.6 * S]} p={[0, 1.2 * S, -4.4 * S]} m={skin.cabeloTras} />}
          </group>
        </group>
      </group>
    </group>
  );
};

const std = (map: THREE.Texture, extra: THREE.MeshStandardMaterialParameters = {}) =>
  new THREE.MeshStandardMaterial({ map, roughness: 0.9, metalness: 0, ...extra });

const usarSkins = () =>
  useMemo(() => {
    // Beto: moletom verde-azulado, calça escura, alça de bolsa
    const ladoB = std(ladoCabeca(CAB_B, SKIN_B, 3));
    const topoB = std(ladoCabeca(CAB_B, CAB_B, 8));
    const trasB = std(ladoCabeca(CAB_B, CAB_B, 6));
    const exprsB = {} as Record<Expr, THREE.Material>;
    (["normal", "esq", "dir", "susto", "pisca", "foco"] as Expr[]).forEach((e) => (exprsB[e] = std(rostoBeto(e))));
    const cabecaB = (e: Expr) => [ladoB, ladoB, topoB, std(ladoCabeca(SKIN_B, SKIN_B, 0)), exprsB[e], trasB];
    const alca = std(ruido("al", "#4A2F1C"));
    const betoBase = {
      tronco: std(ruido("tb", "#2F8C86")),
      braco: std(ruido("bb", "#2A7C77")),
      mao: std(ruido("mb", SKIN_B, 0.03)),
      perna: std(ruido("pb", "#2C3550")),
      pe: std(ruido("peb", "#E9E4DA", 0.03)),
      extra: () => (
        <>
          <mesh position={[0, 6 * S, 2.15 * S]} rotation={[0, 0, 0.75]} material={alca}>
            <boxGeometry args={[1.3 * S, 15 * S, 0.4 * S]} />
          </mesh>
          <Caixa s={[8.2 * S, 2 * S, 4.2 * S]} p={[0, 0.8 * S, 0]} m={std(ruido("cin", "#1F5F5B"))} />
        </>
      ),
    };
    // Lúmen: vestido branco com detalhes dourados, cabelo lilás longo, olhos dourados que brilham
    const ladoL = std(ladoCabeca(CAB_L, CAB_L, 8));
    const rostoN = std(rostoLumen(false), { emissiveMap: brilhoLumen, emissive: new THREE.Color("#FFB030"), emissiveIntensity: 0 });
    const rostoG = std(rostoLumen(true), { emissiveMap: brilhoLumen, emissive: new THREE.Color("#FFB030"), emissiveIntensity: 0 });
    const dourado = std(ruido("ou", "#E0B04A"), { emissive: new THREE.Color("#5A3A00") });
    const lumenBase = {
      tronco: std(ruido("tl", "#F1ECF4", 0.04)),
      braco: std(ruido("bl", "#F6F2F8", 0.04)),
      mao: std(ruido("ml", SKIN_L, 0.02)),
      perna: std(ruido("pl", "#F1ECF4", 0.04)),
      pe: dourado,
      saia: std(ruido("sl", "#ECE5F2", 0.05)),
      cabeloTras: std(ruido("ct", CAB_L, 0.05)),
      extra: () => (
        <>
          <Caixa s={[8.3 * S, 1.4 * S, 4.3 * S]} p={[0, 1 * S, 0]} m={dourado} />
          <Caixa s={[2 * S, 2 * S, 0.5 * S]} p={[0, 9 * S, 2.2 * S]} m={dourado} />
        </>
      ),
    };
    return {
      beto: (e: Expr): Skin => ({ ...betoBase, cabeca: cabecaB(e) }),
      lumen: (glow: number) => {
        const r = glow > 0.05 ? rostoG : rostoN;
        (r as THREE.MeshStandardMaterial).emissiveIntensity = glow * 1.6;
        return { ...lumenBase, cabeca: [ladoL, ladoL, ladoL, ladoL, r, ladoL] } as Skin;
      },
    };
  }, []);

// ======================= Efeitos =======================
const texCirculo = (() => {
  let tex: THREE.Texture | null = null;
  return () => {
    if (tex) return tex;
    const n = 1024;
    const c = document.createElement("canvas");
    c.width = n;
    c.height = n;
    const g = c.getContext("2d")!;
    g.translate(n / 2, n / 2);
    g.strokeStyle = "#FFFFFF";
    g.fillStyle = "#FFFFFF";
    const circ = (r: number, w: number) => {
      g.lineWidth = w;
      g.beginPath();
      g.arc(0, 0, r, 0, Math.PI * 2);
      g.stroke();
    };
    circ(500, 8);
    circ(470, 3);
    circ(330, 6);
    circ(150, 4);
    // estrela de 6 pontas
    for (const off of [0, Math.PI / 3]) {
      g.lineWidth = 5;
      g.beginPath();
      for (let k = 0; k <= 3; k++) {
        const a = off + (k * Math.PI * 2) / 3 - Math.PI / 2;
        k === 0 ? g.moveTo(Math.cos(a) * 470, Math.sin(a) * 470) : g.lineTo(Math.cos(a) * 470, Math.sin(a) * 470);
      }
      g.stroke();
    }
    // runas (traços) entre os anéis
    for (let k = 0; k < 36; k++) {
      const a = (k / 36) * Math.PI * 2;
      g.save();
      g.rotate(a);
      g.fillRect(-6, -455, 12, 26 + (k % 3) * 8);
      if (k % 2 === 0) g.fillRect(-14, -350, 28, 6);
      g.restore();
    }
    tex = new THREE.CanvasTexture(c);
    return tex;
  };
})();

const CirculoMagico: React.FC<{ f: number; inicio: number }> = ({ f, inicio }) => {
  const k = faixa(f, inicio, inicio + 14, saida);
  if (k <= 0) return null;
  const mat = (cor: string, op: number) => (
    <meshBasicMaterial map={texCirculo()} color={cor} transparent opacity={op} blending={THREE.AdditiveBlending} depthWrite={false} toneMapped={false} side={THREE.DoubleSide} />
  );
  const anel = (i: number) => {
    const t = ((f - inicio) / 40 + i / 3) % 1;
    return (
      <mesh key={i} position={[0, 0.05 + t * 2.4, 0]} rotation={[-Math.PI / 2, 0, f * 0.03 * (i % 2 ? 1 : -1)]} scale={1.3 - t * 0.5}>
        <planeGeometry args={[2.2, 2.2]} />
        {mat("#C9A6FF", (1 - t) * 0.7 * k)}
      </mesh>
    );
  };
  return (
    <group>
      <mesh position={[0, 0.03, 0]} rotation={[-Math.PI / 2, 0, f * 0.02]} scale={k}>
        <planeGeometry args={[3.4, 3.4]} />
        {mat("#B48CFF", 1.2)}
      </mesh>
      <mesh position={[0, 0.04, 0]} rotation={[-Math.PI / 2, 0, -f * 0.035]} scale={k * 0.62}>
        <planeGeometry args={[3.4, 3.4]} />
        {mat("#FFD27A", 1.1)}
      </mesh>
      {[0, 1, 2].map(anel)}
      <pointLight position={[0, 0.6, 0]} color="#A57BFF" intensity={18 * k} distance={6} />
      <Fagulhas f={f - inicio} />
    </group>
  );
};

// Partículas subindo.
const Fagulhas: React.FC<{ f: number }> = ({ f }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  const N = 90;
  const geo = useMemo(() => new THREE.BoxGeometry(0.05, 0.05, 0.05), []);
  const mat = useMemo(() => new THREE.MeshBasicMaterial({ color: "#E6D2FF", toneMapped: false }), []);
  useLayoutEffect(() => {
    const m = new THREE.Matrix4();
    for (let i = 0; i < N; i++) {
      const vida = 50 + random(`fv${i}`) * 30;
      const t = (((f + random(`fo${i}`) * vida) % vida) + vida) % vida / vida;
      const a = random(`fa${i}`) * Math.PI * 2;
      const r = 0.3 + random(`fr${i}`) * 1.3;
      const s = f < 0 ? 0 : (1 - t) * 1.4;
      m.compose(new THREE.Vector3(Math.cos(a) * r, t * 3, Math.sin(a) * r), new THREE.Quaternion(), new THREE.Vector3(s, s, s));
      ref.current!.setMatrixAt(i, m);
    }
    ref.current!.instanceMatrix.needsUpdate = true;
  }, [f]);
  return <instancedMesh ref={ref} args={[geo, mat, N]} />;
};

// Feixe de luz que desce do céu.
const Feixe: React.FC<{ f: number }> = ({ f }) => {
  const desce = faixa(f, 168, 196, Easing.in(Easing.cubic));
  const some = 1 - faixa(f, 266, 284) * 0.85 - faixa(f, 300, 330) * 0.15;
  if (f < 168 || some <= 0) return null;
  const base = lerp(40, 0, desce);
  const altura = 40 - base;
  return (
    <group position={[0, 0, 3.6]}>
      <mesh position={[0, base + altura / 2, 0]}>
        <cylinderGeometry args={[0.55, 0.55, Math.max(altura, 0.01), 24, 1, true]} />
        <meshBasicMaterial color="#FFE7B0" transparent opacity={0.32 * some} blending={THREE.AdditiveBlending} depthWrite={false} toneMapped={false} side={THREE.DoubleSide} />
      </mesh>
      <mesh position={[0, base + altura / 2, 0]}>
        <cylinderGeometry args={[0.18, 0.18, Math.max(altura, 0.01), 12, 1, true]} />
        <meshBasicMaterial color="#FFFFFF" transparent opacity={0.55 * some} blending={THREE.AdditiveBlending} depthWrite={false} toneMapped={false} />
      </mesh>
      {desce >= 1 && (
        <mesh position={[0, 0.04, 0]} rotation={[-Math.PI / 2, 0, 0]} scale={1 + faixa(f, 196, 215, saida) * 1.5}>
          <circleGeometry args={[0.8, 32]} />
          <meshBasicMaterial color="#FFE2A0" transparent opacity={0.8 * some} blending={THREE.AdditiveBlending} depthWrite={false} toneMapped={false} />
        </mesh>
      )}
      <pointLight position={[0, 1.2, 0]} color="#FFD89A" intensity={desce * 10 * some} distance={9} />
    </group>
  );
};

// ======================= Roteiro de câmera e poses =======================
type Plano = { de: number; cam: (t: number, f: number) => { p: V3; a: V3; fov: number; foco: V3 } };
const v = (a: V3, b: V3, t: number): V3 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];
// tremidinha de câmera na mão
const mao = (f: number, k = 1): V3 => [Math.sin(f * 0.11) * 0.012 * k, Math.sin(f * 0.17 + 1) * 0.01 * k, Math.cos(f * 0.09) * 0.008 * k];
const soma = (a: V3, b: V3): V3 => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];

const PLANOS: Plano[] = [
  // 1 — plano aberto: Beto deitado na clareira, câmera baixa avançando
  { de: 0, cam: (t) => ({ p: v([4.2, 0.45, 5.4], [2.4, 0.7, 3.2], t), a: [0, 0.35, 0], fov: 50, foco: [0, 0.4, 0] }) },
  // 2 — close no rosto (olha para os lados)
  { de: 75, cam: (t) => ({ p: v([0.45, 1.15, 2.0], [0.3, 1.13, 1.65], t), a: [0, 1.07, 0], fov: 34, foco: [0, 1.07, 0.25] }) },
  // 3 — por trás do Beto olhando para o céu; feixe desce
  { de: 160, cam: (t) => ({ p: v([0.9, 0.55, -2.4], [0.9, 0.75, -2.6], t), a: v([0.2, 9, 8], [0, 1.4, 3.6], faixa(t, 0.25, 0.75)), fov: 52, foco: [0, 1, 3.6] }) },
  // 4a — Lúmen descendo dentro do feixe
  { de: 222, cam: (t) => ({ p: v([3.4, 1.3, 1.4], [2.7, 1.5, 1.9], t), a: [0, 1.6, 3.6], fov: 44, foco: [0, 1.5, 3.6] }) },
  // 4b — close nos olhos brilhando
  { de: 282, cam: (t) => ({ p: v([0.2, 1.8, 1.2], [0.12, 1.78, 1.5], t), a: [0, 1.72, 3.6], fov: 38, foco: [0, 1.74, 3.35] }) },
  // 5a — por cima do ombro da Lúmen, ela aponta para o Beto
  { de: 324, cam: (t) => ({ p: v([0.75, 1.95, 5.1], [0.6, 1.9, 4.8], t), a: [0, 1.4, 0], fov: 40, foco: [0, 1.4, 0] }) },
  // 5b — reação do Beto (susto)
  { de: 362, cam: (t) => ({ p: v([0.18, 1.72, 2.2], [0.12, 1.72, 1.8], t), a: [0, 1.68, 0], fov: 32, foco: [0, 1.7, 0.25] }) },
  // 6 — círculo mágico, câmera alta girando
  { de: 402, cam: (t) => { const a = lerp(-0.9, 0.5, t); return { p: [Math.sin(a) * 4.6, lerp(3.6, 2.6, t), Math.cos(a) * 4.6], a: [0, 0.9, 0], fov: 46, foco: [0, 0.9, 0] }; } },
  // 7 — close do Beto diante do painel
  { de: 489, cam: (t) => ({ p: v([0.45, 1.45, 2.1], [0.3, 1.5, 1.75], t), a: [0, 1.95, 0], fov: 36, foco: [0, 1.7, 0.25] }) },
];

const planoAtual = (f: number) => {
  let i = 0;
  for (let k = 0; k < PLANOS.length; k++) if (f >= PLANOS[k].de) i = k;
  const de = PLANOS[i].de;
  const ate = PLANOS[i + 1]?.de ?? EP1_FRAMES;
  return { i, t: (f - de) / (ate - de) };
};

// Poses por frame (contínuas entre os cortes, mas "trapaceadas" como no cinema).
const poseBeto = (f: number): { pose: Pose; e: Expr } => {
  const levanta = faixa(f, 28, 62, saida); // senta 28–62
  const empe = f >= 324; // a partir do plano 5 ele já está de pé
  if (!empe) {
    // deitado → sentado
    const corpoX = lerp(-Math.PI / 2 + 0.05, -0.12, levanta);
    let e: Expr = f < 40 ? "pisca" : "normal";
    let cabYaw = 0;
    if (f >= 75 && f < 160) {
      // olha para a esquerda, para a direita, pisca
      const lado = interpolate(f, [80, 92, 108, 120, 135], [0, 0.45, 0.45, -0.45, 0], { ...clamp, easing: suave });
      cabYaw = lado;
      e = f < 100 ? "esq" : f < 125 ? "dir" : f > 140 && f < 145 ? "pisca" : "normal";
    }
    if (f >= 160) {
      e = "susto";
      cabYaw = 0;
    }
    const cabPitch = f >= 160 && f < 324 ? -0.35 * faixa(f, 160, 200) : 0;
    return {
      pose: { pos: [0, -12 * S + 0.13, 0], corpoX, pernaE: -Math.PI / 2, pernaD: -Math.PI / 2 + 0.1, bracoE: [lerp(-2.9, -0.5, levanta), -0.15], bracoD: [lerp(-2.9, -0.5, levanta), 0.15], cabYaw, cabPitch },
      e,
    };
  }
  // de pé
  const assusta = f >= 362 && f < 402;
  const magia = f >= 402;
  const abre = faixa(f, 404, 420, saida);
  return {
    pose: {
      pos: [0, 0, 0],
      bracoE: magia ? [-0.2, -0.9 * abre] : assusta ? [-0.35, -0.25] : [0.05, -0.05],
      bracoD: magia ? [-0.2, 0.9 * abre] : assusta ? [-0.35, 0.25] : [-0.05, 0.05],
      cabPitch: f >= 489 ? 0.12 : magia ? -0.15 : 0,
      corpoX: assusta ? -0.06 : 0,
    },
    e: f >= 489 ? (f > 560 ? "susto" : "foco") : assusta || magia ? "susto" : "normal",
  };
};

const poseLumen = (f: number): { pose: Pose; glow: number } | null => {
  if (f < 222) return null;
  const pousa = faixa(f, 222, 268, saida);
  const flutua = Math.sin(f / 12) * 0.04 * (1 - pousa);
  const aponta = faixa(f, 330, 342, saida) * (1 - faixa(f, 395, 402));
  const glow = f >= 282 && f < 324 ? faixa(f, 290, 308) : f >= 324 ? 0.6 : 0;
  return {
    pose: {
      pos: [0, lerp(2.6, 0.04, pousa) + flutua, 3.6],
      rotY: Math.PI,
      bracoE: [lerp(-0.2, 0.05, pousa), lerp(-0.6, -0.1, pousa)],
      bracoD: [lerp(-0.2, -1.5, aponta), lerp(0.6, 0.05, pousa)],
      pernaE: lerp(0.15, 0, pousa),
      pernaD: lerp(-0.1, 0, pousa),
      cabPitch: f >= 282 && f < 324 ? 0.05 : 0.08,
    },
    glow,
  };
};

// ======================= Cena 3D =======================
const SOL = new THREE.Vector3(-16, 20, -34);

const Camera: React.FC<{ f: number; p: V3; a: V3; fov: number }> = ({ p, a, fov }) => {
  const { camera } = useThree();
  camera.position.set(...p);
  (camera as THREE.PerspectiveCamera).fov = fov;
  (camera as THREE.PerspectiveCamera).updateProjectionMatrix();
  camera.lookAt(...a);
  return null;
};

const Cena: React.FC = () => {
  const f = useCurrentFrame();
  const skins = usarSkins();
  const beto = poseBeto(f);
  const lumen = poseLumen(f);
  // Painel do status ilumina o rosto do Beto de azul
  const luzPainel = faixa(f, 454, 470);
  const { i, t } = planoAtual(f);
  const c = PLANOS[i].cam(t, f);
  const camPos = soma(c.p, mao(f, i === 8 ? 2 : 1));
  // Profundidade de campo mais forte nos closes
  const bokeh = [4, 10, 5, 6, 13, 6, 10, 4, 10][i];
  // Lúmen só aparece no plano em que deveria ser vista
  const mostraLumen = lumen && i !== 6 && i !== 7;
  return (
    <>
      <Camera f={f} p={camPos} a={c.a} fov={c.fov} />
      <fogExp2 attach="fog" args={["#E39A5E", 0.03]} />
      <Ceu sol={SOL} />
      <ambientLight intensity={0.35} color="#FFC79A" />
      <hemisphereLight args={["#FFD7A8", "#4A2E18", 0.9]} />
      {/* sol baixo por trás (contraluz alaranjado) com sombras suaves */}
      <directionalLight
        position={[SOL.x * 0.4, SOL.y * 0.4, SOL.z * 0.4]}
        intensity={4.2}
        color="#FFB466"
        castShadow
        shadow-mapSize={[2048, 2048]}
        shadow-camera-left={-16}
        shadow-camera-right={16}
        shadow-camera-top={16}
        shadow-camera-bottom={-16}
        shadow-camera-near={1}
        shadow-camera-far={60}
        shadow-bias={-0.0004}
        shadow-normalBias={0.03}
        shadow-radius={4}
      />
      {/* luz de preenchimento frontal fraca */}
      <directionalLight position={[6, 5, 10]} intensity={1.3} color="#FFE2C4" />
      <pointLight position={[0, 1.9, 0.9]} color="#7FB8FF" intensity={luzPainel * 2.2} distance={3} />
      <Floresta />
      <RaiosDeLuz f={f} />
      <FolhasCaindo f={f} />
      <Feixe f={f} />
      <CirculoMagico f={f} inicio={402} />
      <Boneco pose={beto.pose} skin={skins.beto(beto.e)} />
      {mostraLumen && <Boneco pose={lumen!.pose} skin={skins.lumen(lumen!.glow)} />}
      {mostraLumen && lumen!.glow > 0 && (
        <pointLight position={[0, 2.4, 2.6]} color="#FFC060" intensity={0} distance={2.5} />
      )}
      <PosFX
        quadro={f}
        foco={Math.hypot(camPos[0] - c.foco[0], camPos[1] - c.foco[1], camPos[2] - c.foco[2])}
        bokeh={bokeh}
        sol={SOL}
        forcaRaios={0.5}
        brilho={0.55}
        exposicao={0.82}
      />
    </>
  );
};

// ======================= Camadas 2D =======================
const DESTAQUE: Record<string, string> = {
  floresta: "#FF9A3C",
  nada: "#FF4D4D",
  luz: "#FFD34D",
  garota: "#C9A6FF",
  brilhando: "#FFD34D",
  escolhido: "#FF4D4D",
  habilidade: "#FF4D4D",
  visto: "#FF4D4D",
};

const Legenda: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const lista = PALAVRAS as [string, number, number][];
  let atual = -1;
  for (let k = 0; k < lista.length; k++) {
    const fim = Math.min(lista[k + 1]?.[1] ?? lista[k][2] + 0.3, lista[k][2] + 0.45);
    if (t >= lista[k][1] - 0.03 && t < fim) atual = k;
  }
  if (atual < 0) return null;
  const [txt, ini] = lista[atual];
  const pop = interpolate(t - ini, [0, 0.07, 0.14], [0.75, 1.08, 1], clamp);
  const cor = DESTAQUE[txt.toLowerCase()] ?? "#FFFFFF";
  return (
    <div style={{ position: "absolute", top: 1180, width: "100%", textAlign: "center" }}>
      <span
        style={{
          display: "inline-block",
          fontFamily: POP,
          fontWeight: 800,
          fontSize: 84,
          color: cor,
          letterSpacing: -1,
          transform: `scale(${pop})`,
          WebkitTextStroke: "10px #111",
          paintOrder: "stroke fill",
          textShadow: "0 6px 14px rgba(0,0,0,0.55)",
        }}
      >
        {txt.toLowerCase()}
      </span>
    </div>
  );
};

const Painel: React.FC = () => {
  const f = useCurrentFrame();
  if (f < 452) return null;
  const entra = faixa(f, 452, 466, saida);
  const close = f >= 489;
  const glitch = f >= 527 && f < 585 && Math.floor(f / 2) % 3 !== 0;
  const simbolos = "#@$%&?!*<>/";
  const misterio = glitch
    ? Array.from({ length: 6 }, (_, k) => simbolos[Math.floor(random(`g${Math.floor(f / 2)}${k}`) * simbolos.length)]).join("")
    : "? ? ?";
  const destaca = f >= 498;
  const escala = close ? lerp(1.0, 1.06, faixa(f, 489, 615)) : lerp(0.6, 0.7, entra);
  const topo = close ? 110 : 150;
  const tremor = glitch ? (random(`tx${f}`) - 0.5) * 14 : 0;
  const linha = (rot: string, val: React.ReactNode, cor = "#FFFFFF") => (
    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", margin: "22px 0" }}>
      <span style={{ color: "#BFD3FF", fontSize: 30, letterSpacing: 2 }}>{rot}</span>
      <span style={{ color: cor, fontSize: 40 }}>{val}</span>
    </div>
  );
  const canto = (pos: React.CSSProperties) => (
    <div style={{ position: "absolute", width: 34, height: 34, borderColor: "#EAF2FF", borderStyle: "solid", borderWidth: 0, ...pos }} />
  );
  return (
    <div
      style={{
        position: "absolute",
        left: 540 - 320 + tremor,
        top: topo,
        width: 640,
        transform: `scale(${escala}) perspective(1200px) rotateX(${close ? 4 : 10}deg)`,
        transformOrigin: "50% 0%",
        opacity: entra,
        filter: `blur(${(1 - entra) * 18}px)`,
        fontFamily: POP,
        fontWeight: 700,
      }}
    >
      <div
        style={{
          position: "relative",
          background: "linear-gradient(180deg, rgba(14,22,44,0.88), rgba(8,12,26,0.92))",
          border: "2px solid rgba(160,190,255,0.55)",
          boxShadow: "0 0 40px rgba(110,160,255,0.45), inset 0 0 30px rgba(90,140,255,0.15)",
          padding: "34px 46px 30px",
        }}
      >
        {canto({ left: -6, top: -6, borderLeftWidth: 5, borderTopWidth: 5 })}
        {canto({ right: -6, top: -6, borderRightWidth: 5, borderTopWidth: 5 })}
        {canto({ left: -6, bottom: -6, borderLeftWidth: 5, borderBottomWidth: 5 })}
        {canto({ right: -6, bottom: -6, borderRightWidth: 5, borderBottomWidth: 5 })}
        <div style={{ textAlign: "center", color: "#FFFFFF", fontSize: 40, letterSpacing: 10, fontWeight: 800 }}>STATUS</div>
        <div style={{ height: 2, background: "rgba(190,210,255,0.6)", margin: "16px 0 8px" }} />
        {linha("NOME", "BETO")}
        {linha("NÍVEL", "1")}
        {linha(
          "HABILIDADE",
          <span style={{ textShadow: destaca ? "0 0 18px rgba(255,60,60,0.9)" : "none", fontWeight: 800 }}>{misterio}</span>,
          destaca ? "#FF4A4A" : "#FFFFFF",
        )}
        {linha("RARIDADE", destaca && f > 545 ? "DESCONHECIDA" : "—", destaca && f > 545 ? "#FFD34D" : "#FFFFFF")}
      </div>
    </div>
  );
};

const Flash: React.FC = () => {
  const f = useCurrentFrame();
  // clarão quando o feixe toca o chão e quando o círculo acende
  const a = interpolate(f, [194, 197, 214], [0, 0.85, 0], clamp) + interpolate(f, [402, 404, 416], [0, 0.55, 0], clamp);
  // fade de preto no início e final com cartela
  const ini = interpolate(f, [0, 12], [1, 0], clamp);
  return (
    <>
      <AbsoluteFill style={{ background: "#FFF6E0", opacity: a }} />
      <AbsoluteFill style={{ background: "#000", opacity: ini }} />
    </>
  );
};

const Cartela: React.FC = () => {
  const f = useCurrentFrame();
  if (f < 582) return null;
  const k = faixa(f, 582, 596, saida);
  return (
    <AbsoluteFill style={{ background: `rgba(0,0,0,${0.85 * k})`, justifyContent: "center", alignItems: "center", flexDirection: "column" }}>
      <div style={{ fontFamily: POP, fontWeight: 800, fontSize: 120, color: "#FFFFFF", letterSpacing: 6, opacity: k, transform: `scale(${lerp(1.2, 1, k)})`, WebkitTextStroke: "8px #000", paintOrder: "stroke fill" }}>
        PARTE 1
      </div>
      <div style={{ fontFamily: POP, fontWeight: 700, fontSize: 44, color: "#FF9A3C", opacity: faixa(f, 592, 604), marginTop: 10 }}>continua…</div>
    </AbsoluteFill>
  );
};

// Gradação de cor quente por cima de tudo (como o "look" das referências).
const Gradacao: React.FC = () => (
  <AbsoluteFill
    style={{
      background: "linear-gradient(180deg, rgba(255,170,90,0.10) 0%, rgba(255,140,60,0.0) 45%, rgba(40,10,0,0.25) 100%)",
      mixBlendMode: "soft-light",
    }}
  />
);

export const Episodio1: React.FC = () => {
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <ThreeCanvas width={width} height={height} camera={{ fov: 45, near: 0.05, far: 80 }} gl={{ antialias: false }} shadows>
        <Cena />
      </ThreeCanvas>
      <Gradacao />
      <Painel />
      <Flash />
      <Legenda />
      <Cartela />
      <Audio src={staticFile("blocos/narracao.mp3")} />
      <Audio src={staticFile("blocos/trilha.wav")} volume={0.55} />
    </AbsoluteFill>
  );
};
