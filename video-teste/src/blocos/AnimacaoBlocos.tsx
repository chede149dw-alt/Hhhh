import React, { useMemo } from "react";
import * as THREE from "three";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import {
  AbsoluteFill,
  Easing,
  interpolate,
  random,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { loadFont } from "@remotion/fonts";

// Animação 3D em blocos (personagem e cenário originais).
// Cenas: 0-90 caminhada | 90-150 pulo + aceno | 150-240 câmera gira e título.

const PIXEL = "PixelArte";
loadFont({ family: PIXEL, url: staticFile("fonts/press-start-2p-latin-400-normal.woff2"), weight: "400" });

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = Easing.bezier(0.45, 0, 0.55, 1);

// ---------- Texturas pixeladas 8x8 (filtro "Nearest" = pixel nítido) ----------
const pixelTex = (seed: string, cores: string[], fn?: (x: number, y: number) => string | null) => {
  const n = 8;
  const data = new Uint8Array(n * n * 4);
  for (let y = 0; y < n; y++) {
    for (let x = 0; x < n; x++) {
      const hex = fn?.(x, y) ?? cores[Math.floor(random(`${seed}${x}-${y}`) * cores.length)];
      const c = new THREE.Color(hex);
      const i = (y * n + x) * 4;
      data[i] = c.r * 255;
      data[i + 1] = c.g * 255;
      data[i + 2] = c.b * 255;
      data[i + 3] = 255;
    }
  }
  const t = new THREE.DataTexture(data, n, n);
  t.magFilter = THREE.NearestFilter;
  t.minFilter = THREE.NearestFilter;
  t.colorSpace = THREE.SRGBColorSpace;
  t.needsUpdate = true;
  return t;
};

const useMateriais = () =>
  useMemo(() => {
    const m = (t: THREE.Texture) => new THREE.MeshLambertMaterial({ map: t });
    const gramaTopo = pixelTex("gt", ["#5DA130", "#6DB83A", "#4E8C27", "#7BC94A"]);
    const terra = pixelTex("te", ["#7A5233", "#8B6040", "#6A4529", "#93694A"]);
    // lado da grama: faixa verde em cima, terra embaixo
    const ladoData = pixelTex("gl2", [], (x, y) => {
      // DataTexture tem y=0 embaixo
      const limite = 6 - Math.floor(random(`gx${x}`) * 2);
      if (y >= limite) return ["#5DA130", "#6DB83A"][x % 2];
      return ["#7A5233", "#8B6040", "#6A4529"][Math.floor(random(`gd${x}${y}`) * 3)];
    });
    const tronco = pixelTex("tr", [], (x) => (x % 3 === 0 ? "#5A3A1E" : "#6E4A28"));
    const folha = pixelTex("fo", ["#2F7D2A", "#3A9234", "#25661F", "#46A33E"]);
    const pedra = pixelTex("pe", ["#8A8A8A", "#9A9A9A", "#7A7A7A", "#A5A5A5"]);
    return {
      grama: [m(ladoData), m(ladoData), m(gramaTopo), m(terra), m(ladoData), m(ladoData)],
      terra: m(terra),
      tronco: m(tronco),
      folha: m(folha),
      pedra: m(pedra),
    };
  }, []);

// ---------- Mundo de blocos ----------
const ALT = (x: number, z: number) => {
  // morrinhos suaves só longe do caminho (z perto de 0 é plano)
  const longe = Math.max(0, Math.abs(z) - 3);
  return Math.floor((Math.sin(x * 0.35) + Math.cos(z * 0.45 + x * 0.1)) * 0.6 * Math.min(1, longe / 3) + longe * 0.25);
};

const Mundo: React.FC = () => {
  const mat = useMateriais();
  const blocos = useMemo(() => {
    const lista: { p: [number, number, number]; tipo: "grama" | "terra" | "pedra" }[] = [];
    for (let x = -14; x <= 22; x++) {
      for (let z = -14; z <= 8; z++) {
        const h = ALT(x, z);
        lista.push({ p: [x, h, z], tipo: "grama" });
        lista.push({ p: [x, h - 1, z], tipo: "terra" });
        if (random(`pd${x}${z}`) > 0.94 && z < -3) lista.push({ p: [x, h + 1, z], tipo: "pedra" });
      }
    }
    return lista;
  }, []);

  const arvores: [number, number][] = [[-6, -5], [1, -7], [8, -6], [15, -8], [21, -6], [-11, -8], [5, -11], [12, -12], [-3, -11]];
  const geo = useMemo(() => new THREE.BoxGeometry(1, 1, 1), []);

  return (
    <group>
      {blocos.map((b, i) => (
        <mesh key={i} geometry={geo} position={b.p} material={b.tipo === "grama" ? mat.grama : b.tipo === "terra" ? mat.terra : mat.pedra} />
      ))}
      {arvores.map(([x, z], i) => {
        const h = ALT(x, z);
        const alt = 4 + Math.floor(random(`ar${i}`) * 2);
        const folhas: [number, number, number][] = [];
        for (let dx = -2; dx <= 2; dx++)
          for (let dz = -2; dz <= 2; dz++)
            for (let dy = 0; dy < 3; dy++) {
              const r = Math.abs(dx) + Math.abs(dz);
              if (dy === 2 && r > 1) continue;
              if (r === 4 && random(`fl${i}${dx}${dz}${dy}`) > 0.4) continue;
              folhas.push([x + dx, h + alt - 1 + dy, z + dz]);
            }
        return (
          <group key={`a${i}`}>
            {Array.from({ length: alt }).map((_, k) => (
              <mesh key={k} geometry={geo} position={[x, h + 1 + k, z]} material={mat.tronco} />
            ))}
            {folhas.map((p, k) => (
              <mesh key={`f${k}`} geometry={geo} position={p} material={mat.folha} />
            ))}
          </group>
        );
      })}
    </group>
  );
};

// ---------- Nuvens de blocos ----------
const Nuvens: React.FC<{ frame: number }> = ({ frame }) => {
  const nuvens = [[-8, 14, -18, 6], [8, 15, -22, 8], [22, 13, -16, 5], [-20, 16, -25, 7]];
  return (
    <group>
      {nuvens.map(([x, y, z, w], i) => (
        <mesh key={i} position={[x + frame * 0.02, y, z]}>
          <boxGeometry args={[w, 1, w * 0.5]} />
          <meshBasicMaterial color="#FFFFFF" transparent opacity={0.92} />
        </mesh>
      ))}
    </group>
  );
};

// ---------- Personagem "Beto" (design original) ----------
const Parte: React.FC<{ size: [number, number, number]; pos: [number, number, number]; cor: string }> = ({ size, pos, cor }) => (
  <mesh position={pos}>
    <boxGeometry args={size} />
    <meshLambertMaterial color={cor} />
  </mesh>
);

const Personagem: React.FC<{ frame: number }> = ({ frame }) => {
  // Posição: caminha de x=-6 até x=4 nos frames 0-90
  const x = interpolate(frame, [0, 90], [-6, 4], clamp);
  const andando = frame < 90;
  const fase = (frame / 18) * Math.PI * 2; // ciclo de 18 frames
  const balanco = andando ? Math.sin(fase) * 0.7 : 0;

  // Pulo: antecipação (agacha) 95-102, sobe e desce 102-122
  const agacha = interpolate(frame, [95, 102, 104, 122, 126, 132], [0, 1, 0, 0, 0.6, 0], clamp);
  const alturaPulo = frame >= 102 && frame <= 122 ? Math.sin(((frame - 102) / 20) * Math.PI) * 1.6 : 0;
  const esticar = frame >= 102 && frame <= 112 ? 1.08 : 1;
  const escalaY = (1 - agacha * 0.15) * esticar;

  // Aceno: braço direito sobe e balança 130-175
  const ergue = interpolate(frame, [128, 136, 170, 178], [0, 1, 1, 0], { ...clamp, easing: ease });
  const acenoZ = ergue * 2.6 + Math.sin(frame * 0.6) * 0.35 * ergue;

  // Cabeça olha para a câmera durante o aceno e balança levemente na caminhada
  const virar = interpolate(frame, [85, 95], [0, -0.6], { ...clamp, easing: ease });
  const cabecaBob = andando ? Math.abs(Math.sin(fase)) * 0.04 : 0;

  // Rotação do corpo: de lado (andando para +x) e depois de frente para a câmera
  const rotY = interpolate(frame, [85, 98], [Math.PI / 2, 0.25], { ...clamp, easing: ease });

  const S = 1 / 16; // 1 "pixel" do modelo
  const PELE = "#E8B48A";
  const CAMISA = "#E07A2E";
  const CALCA = "#2F4F8F";
  const CABELO = "#3A2516";
  const SAPATO = "#2A2A2A";

  return (
    <group position={[x, 0.5 + alturaPulo, 0]} rotation={[0, rotY, 0]} scale={[1, escalaY, 1]}>
      {/* pernas: pivô no quadril (y = 12px) */}
      <group position={[-2 * S, 12 * S, 0]} rotation={[balanco, 0, 0]}>
        <Parte size={[4 * S, 12 * S, 4 * S]} pos={[0, -6 * S, 0]} cor={CALCA} />
        <Parte size={[4.1 * S, 2 * S, 4.1 * S]} pos={[0, -11 * S, 0]} cor={SAPATO} />
      </group>
      <group position={[2 * S, 12 * S, 0]} rotation={[-balanco, 0, 0]}>
        <Parte size={[4 * S, 12 * S, 4 * S]} pos={[0, -6 * S, 0]} cor={CALCA} />
        <Parte size={[4.1 * S, 2 * S, 4.1 * S]} pos={[0, -11 * S, 0]} cor={SAPATO} />
      </group>
      {/* tronco */}
      <Parte size={[8 * S, 12 * S, 4 * S]} pos={[0, 18 * S, 0]} cor={CAMISA} />
      <Parte size={[8.1 * S, 1.5 * S, 4.1 * S]} pos={[0, 12.7 * S, 0]} cor="#5A3A1E" />
      {/* braços: pivô no ombro (y = 24px) */}
      <group position={[-6 * S, 23 * S, 0]} rotation={[-balanco, 0, 0]}>
        <Parte size={[4 * S, 12 * S, 4 * S]} pos={[0, -5 * S, 0]} cor={CAMISA} />
        <Parte size={[4.05 * S, 4 * S, 4.05 * S]} pos={[0, -9 * S, 0]} cor={PELE} />
      </group>
      <group position={[6 * S, 23 * S, 0]} rotation={[balanco * (1 - ergue), 0, acenoZ]}>
        <Parte size={[4 * S, 12 * S, 4 * S]} pos={[0, -5 * S, 0]} cor={CAMISA} />
        <Parte size={[4.05 * S, 4 * S, 4.05 * S]} pos={[0, -9 * S, 0]} cor={PELE} />
      </group>
      {/* cabeça: pivô no pescoço */}
      <group position={[0, 24 * S + cabecaBob, 0]} rotation={[0, virar * 0.5, 0]}>
        <Parte size={[8 * S, 8 * S, 8 * S]} pos={[0, 4 * S, 0]} cor={PELE} />
        <Parte size={[8.3 * S, 2.5 * S, 8.3 * S]} pos={[0, 7.2 * S, 0]} cor={CABELO} />
        <Parte size={[8.3 * S, 5 * S, 2 * S]} pos={[0, 5 * S, -3.3 * S]} cor={CABELO} />
        {/* olhos e boca (frente = +z) */}
        <Parte size={[1.5 * S, 1.5 * S, 0.3 * S]} pos={[-2 * S, 4 * S, 4.1 * S]} cor="#FFFFFF" />
        <Parte size={[1.5 * S, 1.5 * S, 0.3 * S]} pos={[2 * S, 4 * S, 4.1 * S]} cor="#FFFFFF" />
        <Parte size={[0.8 * S, 1.2 * S, 0.4 * S]} pos={[-1.7 * S, 3.9 * S, 4.15 * S]} cor="#2B3A67" />
        <Parte size={[0.8 * S, 1.2 * S, 0.4 * S]} pos={[2.3 * S, 3.9 * S, 4.15 * S]} cor="#2B3A67" />
        <Parte size={[3 * S, 0.8 * S, 0.3 * S]} pos={[0, 1.8 * S, 4.1 * S]} cor="#8A4B3A" />
      </group>
    </group>
  );
};

// ---------- Câmera ----------
const Camera: React.FC<{ frame: number }> = ({ frame }) => {
  const { camera } = useThree();
  const alvoX = interpolate(frame, [0, 90], [-6, 4], clamp);
  // 0-90: acompanha de lado | 90-150: aproxima de frente | 150-240: gira em volta
  const giro = interpolate(frame, [150, 240], [0, -Math.PI * 0.3], { ...clamp, easing: ease });
  const dist = interpolate(frame, [0, 90, 120, 150, 240], [9, 9, 6, 6, 10], { ...clamp, easing: ease });
  const alt = interpolate(frame, [0, 90, 120, 240], [2.6, 2.6, 2.2, 5], { ...clamp, easing: ease });
  const ang = interpolate(frame, [0, 90, 120], [0.15, 0.15, 0.25], { ...clamp, easing: ease }) + giro;
  camera.position.set(alvoX + Math.sin(ang) * dist, alt, Math.cos(ang) * dist);
  const pulo = frame >= 102 && frame <= 122 ? Math.sin(((frame - 102) / 20) * Math.PI) * 1.0 : 0;
  camera.lookAt(alvoX, 1.2 + pulo, 0);
  return null;
};

// ---------- Cena 3D ----------
const Cena: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <>
      <color attach="background" args={["#8EC9F5"]} />
      <fog attach="fog" args={["#8EC9F5", 14, 34]} />
      <ambientLight intensity={0.9} color="#C8DCFF" />
      <directionalLight position={[8, 14, 6]} intensity={2.2} color="#FFF2D6" />
      <hemisphereLight args={["#BFE3FF", "#4E7A2E", 0.5]} />
      <Camera frame={frame} />
      {/* sol quadrado */}
      <mesh position={[-14, 18, -30]}>
        <boxGeometry args={[4, 4, 0.2]} />
        <meshBasicMaterial color="#FFF3A0" fog={false} />
      </mesh>
      <Nuvens frame={frame} />
      <Mundo />
      <Personagem frame={frame} />
    </>
  );
};

// ---------- Textos sobrepostos ----------
const Legenda: React.FC<{ texto: string; de: number; ate: number; y: number; tam?: number }> = ({ texto, de, ate, y, tam = 64 }) => {
  const frame = useCurrentFrame();
  const entra = interpolate(frame, [de, de + 8], [0, 1], { ...clamp, easing: Easing.out(Easing.back(2)) });
  const sai = interpolate(frame, [ate - 6, ate], [1, 0], clamp);
  if (frame < de || frame > ate) return null;
  return (
    <div
      style={{
        position: "absolute",
        top: y,
        width: "100%",
        textAlign: "center",
        fontFamily: PIXEL,
        fontSize: tam,
        lineHeight: 1.4,
        color: "#FFFFFF",
        textShadow: "6px 6px 0 #1B1B1B",
        transform: `scale(${entra})`,
        opacity: sai,
        padding: "0 60px",
        boxSizing: "border-box",
      }}
    >
      {texto}
    </div>
  );
};

export const AnimacaoBlocos: React.FC = () => {
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill>
      <ThreeCanvas width={width} height={height} camera={{ fov: 55, near: 0.1, far: 100 }}>
        <Cena />
      </ThreeCanvas>
      <Legenda texto="ESSE É O BETO" de={10} ate={85} y={260} />
      <Legenda texto="PULA!" de={98} ate={128} y={160} tam={110} />
      <Legenda texto="OI!" de={134} ate={175} y={160} tam={110} />
      <Legenda texto="FEITO DE BLOCOS" de={185} ate={240} y={240} />
      <Legenda texto="por código, com Claude" de={195} ate={240} y={1700} tam={34} />
    </AbsoluteFill>
  );
};
