// Cenários do filme fora do lago: interior da casa (quarto / cozinha), dentro da névoa e a mina do fole.
import * as THREE from "three";
import React, { useLayoutEffect, useMemo, useRef } from "react";
import { useThree } from "@react-three/fiber";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { canvasTex, plankTex, dirtTex, stoneBlockTex } from "../lib/tex";
import { Fumaca } from "../lib/fumaca";
import { Particulas } from "../Efeitos";
import { Lampiao } from "../Mundo";
import { Cristais } from "./personagens";
import { rng, V3 } from "../lib/util";

const AmbienteCor: React.FC<{ cor: string; forca: number }> = ({ cor, forca }) => {
  const { gl, scene } = useThree();
  useLayoutEffect(() => {
    const s = new THREE.Scene();
    s.background = new THREE.Color(cor);
    const pm = new THREE.PMREMGenerator(gl);
    const rt = pm.fromScene(s, 0.04);
    scene.environment = rt.texture;
    scene.environmentIntensity = forca;
    pm.dispose();
    return () => rt.dispose();
  }, [gl, scene, cor, forca]);
  return null;
};

const Sol: React.FC<{ pos: V3; alvo: V3; cor: string; i: number; tam?: number }> = ({ pos, alvo, cor, i, tam = 30 }) => {
  const ref = useRef<THREE.DirectionalLight>(null);
  useLayoutEffect(() => {
    const l = ref.current!;
    l.target.position.set(...alvo);
    l.target.updateMatrixWorld();
    const c = l.shadow.camera as THREE.OrthographicCamera;
    c.left = -tam;
    c.right = tam;
    c.top = tam;
    c.bottom = -tam;
    c.near = 1;
    c.far = 200;
    c.updateProjectionMatrix();
    l.shadow.mapSize.set(2048, 2048);
    l.shadow.bias = -0.0004;
    l.shadow.normalBias = 0.03;
  }, [alvo, tam]);
  return <directionalLight ref={ref} position={pos} color={cor} intensity={i} castShadow />;
};

// ============ INTERIOR ============
function rebocoTex() {
  return canvasTex("reboco", 512, 512, (ctx, w, h) => {
    ctx.fillStyle = "#e6d3b0";
    ctx.fillRect(0, 0, w, h);
    const r = rng(12);
    for (let i = 0; i < 1600; i++) {
      ctx.fillStyle = `rgba(${r() > 0.5 ? 255 : 120},${r() > 0.5 ? 230 : 90},${r() > 0.5 ? 200 : 60},${0.05 * r()})`;
      ctx.fillRect(r() * w, r() * h, 6 + r() * 20, 4 + r() * 14);
    }
  });
}
function colchaTex() {
  return canvasTex("colcha", 512, 512, (ctx, w, h) => {
    const cores = ["#b8483a", "#e9d8b4", "#3f6b8a", "#d9a441", "#6c8a4a", "#8a4a6a"];
    const r = rng(8);
    const n = 6;
    for (let i = 0; i < n; i++)
      for (let j = 0; j < n; j++) {
        ctx.fillStyle = cores[Math.floor(r() * cores.length)];
        ctx.fillRect((i * w) / n, (j * h) / n, w / n, h / n);
        ctx.strokeStyle = "rgba(255,255,255,0.5)";
        ctx.setLineDash([6, 5]);
        ctx.lineWidth = 3;
        ctx.strokeRect((i * w) / n + 5, (j * h) / n + 5, w / n - 10, h / n - 10);
      }
  });
}
function janelaNoiteTex() {
  return canvasTex("janNoite", 256, 256, (ctx, w, h) => {
    const g = ctx.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, "#0b1438");
    g.addColorStop(1, "#2b3d78");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
    const r = rng(3);
    for (let i = 0; i < 60; i++) {
      ctx.fillStyle = `rgba(255,255,255,${0.4 + r() * 0.6})`;
      ctx.fillRect(r() * w, r() * h * 0.8, 2, 2);
    }
    ctx.fillStyle = "#f4f0dc";
    ctx.beginPath();
    ctx.arc(w * 0.72, h * 0.25, 18, 0, 7);
    ctx.fill();
  });
}

export const Interior: React.FC<{ t: number; modo: "quarto" | "cozinha"; vela?: number }> = ({ t, modo, vela = 1 }) => {
  const m = useMemo(
    () => ({
      piso: new THREE.MeshStandardMaterial({ map: plankTex([3, 3], 30), roughness: 0.8 }),
      parede: new THREE.MeshStandardMaterial({ map: rebocoTex(), roughness: 0.95 }),
      viga: new THREE.MeshStandardMaterial({ color: "#4a2e1a", roughness: 0.85 }),
      madeira: new THREE.MeshStandardMaterial({ map: plankTex([1, 1], 28), roughness: 0.8 }),
      colcha: new THREE.MeshStandardMaterial({ map: colchaTex(), roughness: 0.9 }),
      branco: new THREE.MeshStandardMaterial({ color: "#f1ead8", roughness: 0.9 }),
      vidro: new THREE.MeshBasicMaterial({ map: janelaNoiteTex() }),
      cera: new THREE.MeshStandardMaterial({ color: "#f4ead0", roughness: 0.6 }),
      chama: new THREE.MeshBasicMaterial({ color: new THREE.Color(3, 2.1, 0.9), toneMapped: false }),
      toalha: new THREE.MeshStandardMaterial({ color: "#c9584a", roughness: 0.9 }),
      pedra: new THREE.MeshStandardMaterial({ map: stoneBlockTex([2, 2]), roughness: 0.95 }),
      brasa: new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 0.8, 0.25), toneMapped: false }),
      pote: new THREE.MeshStandardMaterial({ color: "#a8603a", roughness: 0.7 }),
    }),
    []
  );
  const tremor = 1 + Math.sin(t * 13) * 0.06 + Math.sin(t * 29) * 0.04;
  const W = 8,
    D = 6,
    H = 3.2;
  const vela1: V3 = modo === "quarto" ? [-0.9, 0.62, -1.9] : [1.45, 0.98, -0.15];
  return (
    <>
      <AmbienteCor cor="#3a2a22" forca={0.4} />
      <color attach="background" args={["#120c0a"]} />
      <hemisphereLight args={["#56607e", "#2a1a12", 0.35]} />
      {/* luar entrando pela janela */}
      <directionalLight position={[3, 5, -9]} color="#6f86d8" intensity={0.5} />
      <pointLight position={[vela1[0], vela1[1] + 0.25, vela1[2]]} color="#ffa24c" intensity={vela * 9 * tremor} distance={10} decay={1.6} castShadow shadow-mapSize-width={1024} shadow-mapSize-height={1024} shadow-bias={-0.002} />
      {modo === "cozinha" && <pointLight position={[3.4, 0.7, 0.6]} color="#ff7a30" intensity={5 * tremor} distance={7} decay={1.8} />}
      {/* piso, paredes, teto */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} material={m.piso} receiveShadow>
        <planeGeometry args={[W, D]} />
      </mesh>
      <mesh position={[0, H / 2, -D / 2]} material={m.parede} receiveShadow>
        <planeGeometry args={[W, H]} />
      </mesh>
      <mesh position={[-W / 2, H / 2, 0]} rotation={[0, Math.PI / 2, 0]} material={m.parede} receiveShadow>
        <planeGeometry args={[D, H]} />
      </mesh>
      <mesh position={[W / 2, H / 2, 0]} rotation={[0, -Math.PI / 2, 0]} material={m.parede} receiveShadow>
        <planeGeometry args={[D, H]} />
      </mesh>
      <mesh position={[0, H / 2, D / 2]} rotation={[0, Math.PI, 0]} material={m.parede} receiveShadow>
        <planeGeometry args={[W, H]} />
      </mesh>
      <mesh position={[0, H, 0]} rotation={[Math.PI / 2, 0, 0]} material={m.madeira}>
        <planeGeometry args={[W, D]} />
      </mesh>
      {/* vigas */}
      {[-3, -1, 1, 3].map((x) => (
        <mesh key={x} position={[x, H - 0.12, 0]} material={m.viga} castShadow>
          <boxGeometry args={[0.22, 0.24, D]} />
        </mesh>
      ))}
      {[-W / 2 + 0.1, W / 2 - 0.1].map((x) => (
        <mesh key={`p${x}`} position={[x, H / 2, -D / 2 + 0.1]} material={m.viga}>
          <boxGeometry args={[0.2, H, 0.2]} />
        </mesh>
      ))}
      <mesh position={[0, 0.1, -D / 2 + 0.03]} material={m.viga}>
        <boxGeometry args={[W, 0.2, 0.06]} />
      </mesh>
      {/* janela */}
      <group position={[1.6, 1.75, -D / 2 + 0.02]}>
        <mesh material={m.vidro}>
          <planeGeometry args={[1.1, 1.0]} />
        </mesh>
        {[
          [0, 0.53, 1.3, 0.1],
          [0, -0.53, 1.3, 0.1],
          [-0.6, 0, 0.1, 1.15],
          [0.6, 0, 0.1, 1.15],
          [0, 0, 0.06, 1.0],
          [0, 0, 1.1, 0.06],
        ].map(([x, y, w, h], i) => (
          <mesh key={i} position={[x, y, 0.03]} material={m.viga}>
            <boxGeometry args={[w, h, 0.08]} />
          </mesh>
        ))}
      </group>
      {/* vela */}
      <group position={vela1}>
        <mesh position={[0, 0.1, 0]} material={m.cera} castShadow>
          <cylinderGeometry args={[0.04, 0.045, 0.2, 10]} />
        </mesh>
        <mesh position={[0, 0.0, 0]} material={m.pote}>
          <cylinderGeometry args={[0.09, 0.1, 0.03, 12]} />
        </mesh>
        <mesh position={[Math.sin(t * 7) * 0.004, 0.24, 0]} scale={[1, tremor, 1]} material={m.chama}>
          <sphereGeometry args={[0.022, 8, 8]} />
        </mesh>
      </group>
      {modo === "quarto" ? (
        <group>
          {/* cama */}
          <group position={[-2.3, 0, -1.6]}>
            <mesh position={[0, 0.25, 0]} material={m.madeira} castShadow receiveShadow>
              <boxGeometry args={[2.6, 0.5, 1.5]} />
            </mesh>
            <mesh position={[0, 0.58, 0]} material={m.colcha} castShadow receiveShadow>
              <boxGeometry args={[2.5, 0.22, 1.45]} />
            </mesh>
            <mesh position={[-1.0, 0.75, 0]} material={m.branco} castShadow>
              <boxGeometry args={[0.45, 0.16, 1.0]} />
            </mesh>
            <mesh position={[-1.35, 0.6, 0]} material={m.madeira} castShadow>
              <boxGeometry args={[0.12, 1.2, 1.6]} />
            </mesh>
          </group>
          {/* banquinho da vela */}
          <mesh position={[-0.9, 0.3, -1.9]} material={m.madeira} castShadow>
            <boxGeometry args={[0.45, 0.6, 0.45]} />
          </mesh>
          {/* baú */}
          <mesh position={[2.6, 0.35, -2.3]} material={m.madeira} castShadow receiveShadow>
            <boxGeometry args={[1.3, 0.7, 0.8]} />
          </mesh>
        </group>
      ) : (
        <group>
          {/* mesa */}
          <mesh position={[0.6, 0.94, 0.2]} material={m.madeira} castShadow receiveShadow>
            <boxGeometry args={[2.2, 0.08, 1.2]} />
          </mesh>
          <mesh position={[0.6, 0.985, 0.2]} material={m.toalha} receiveShadow>
            <boxGeometry args={[1.0, 0.01, 1.22]} />
          </mesh>
          {[
            [-0.4, -0.3],
            [1.6, -0.3],
            [-0.4, 0.7],
            [1.6, 0.7],
          ].map(([x, z], i) => (
            <mesh key={i} position={[x, 0.45, z]} material={m.madeira} castShadow>
              <boxGeometry args={[0.1, 0.9, 0.1]} />
            </mesh>
          ))}
          {[-0.9, 2.1].map((x) => (
            <mesh key={x} position={[x, 0.3, 0.2]} material={m.madeira} castShadow>
              <boxGeometry args={[0.5, 0.6, 0.5]} />
            </mesh>
          ))}
          {/* lareira */}
          <group position={[3.7, 0, 0.6]}>
            <mesh position={[0, 0.9, 0]} material={m.pedra} castShadow receiveShadow>
              <boxGeometry args={[0.6, 1.8, 1.8]} />
            </mesh>
            <mesh position={[-0.31, 0.4, 0]} rotation={[0, -Math.PI / 2, 0]} material={m.brasa}>
              <planeGeometry args={[0.9, 0.3]} />
            </mesh>
          </group>
          {/* prateleira com potes */}
          <mesh position={[-1.8, 1.7, -2.85]} material={m.madeira} castShadow>
            <boxGeometry args={[2, 0.06, 0.3]} />
          </mesh>
          {[-2.5, -2.1, -1.6, -1.2].map((x, i) => (
            <mesh key={x} position={[x, 1.85 + (i % 2) * 0.04, -2.85]} material={m.pote} castShadow>
              <cylinderGeometry args={[0.1, 0.13, 0.25 + (i % 2) * 0.08, 10]} />
            </mesh>
          ))}
        </group>
      )}
      <Particulas frame={t * 30} centro={[0, 0.3, 0]} tam={[6, 2.6, 4]} n={160} tamanho={0.02} cor="#ffcf9a" seed={4} />
    </>
  );
};

// ============ DENTRO DA NÉVOA ============
export const NEVOA_COR = "#8f9d93";
export const Nevoa: React.FC<{ t: number; densidade?: number; cor?: string; luz?: number }> = ({ t, densidade = 0.085, cor = NEVOA_COR, luz = 1 }) => {
  const m = useMemo(() => {
    const chao = new THREE.MeshStandardMaterial({ map: dirtTex([40, 40]), color: "#8a9a86", roughness: 1 });
    return {
      chao,
      trilha: new THREE.MeshStandardMaterial({ map: dirtTex([2, 40]), color: "#6e7468", roughness: 1 }),
      pedra: new THREE.MeshStandardMaterial({ color: "#6f7a72", roughness: 0.95, flatShading: true }),
      tronco: new THREE.MeshStandardMaterial({ color: "#3e3a34", roughness: 1, flatShading: true }),
    };
  }, []);
  const { pedras, galhos } = useMemo(() => {
    const r = rng(17);
    const ps: THREE.BufferGeometry[] = [];
    for (let i = 0; i < 90; i++) {
      const x = (r() - 0.5) * 160,
        z = (r() - 0.5) * 160;
      if (Math.abs(z + 6) < 4) continue;
      const g = new THREE.DodecahedronGeometry(0.3 + r() * 1.4, 0);
      g.scale(1, 0.6 + r() * 0.5, 1);
      g.rotateY(r() * 6);
      g.translate(x, 0.2, z);
      ps.push(g);
    }
    const gs: THREE.BufferGeometry[] = [];
    for (let i = 0; i < 40; i++) {
      const x = (r() - 0.5) * 140,
        z = (r() - 0.5) * 140;
      if (Math.abs(z + 6) < 5 || Math.hypot(x, z) < 4) continue;
      const h = 3 + r() * 5;
      const tr = new THREE.CylinderGeometry(0.12, 0.3, h, 5);
      tr.translate(x, h / 2, z);
      gs.push(tr);
      for (let k = 0; k < 3; k++) {
        const L = 1 + r() * 2;
        const b = new THREE.CylinderGeometry(0.04, 0.1, L, 4);
        b.translate(0, L / 2, 0);
        b.rotateZ((r() - 0.5) * 2.2);
        b.rotateY(r() * 6);
        b.translate(x, h * (0.5 + r() * 0.45), z);
        gs.push(b);
      }
    }
    const merge = (a: THREE.BufferGeometry[]) => mergeGeometries(a.map((g) => (g.index ? g.toNonIndexed() : g)))!;
    return { pedras: merge(ps), galhos: merge(gs) };
  }, []);
  return (
    <>
      <AmbienteCor cor={cor} forca={0.5} />
      <color attach="background" args={[cor]} />
      <fogExp2 attach="fog" args={[cor, densidade]} />
      <hemisphereLight args={["#b8c6bc", "#3a443e", 0.75 * luz]} />
      <Sol pos={[10, 40, 15]} alvo={[0, 0, 0]} cor="#cfd8d0" i={0.5 * luz} />
      <mesh rotation={[-Math.PI / 2, 0, 0]} material={m.chao} receiveShadow>
        <planeGeometry args={[400, 400]} />
      </mesh>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.01, -6]} material={m.trilha} receiveShadow>
        <planeGeometry args={[400, 3.2]} />
      </mesh>
      <mesh geometry={pedras} material={m.pedra} castShadow receiveShadow />
      <mesh geometry={galhos} material={m.tronco} castShadow />
      <Fumaca t={t} n={70} seed={11} cor={cor} opacidade={0.55} tamanho={[3, 7]} modo={{ tipo: "deriva", centro: new THREE.Vector3(0, 1.2, -3), tam: new THREE.Vector3(40, 2.5, 26), vel: 0.6 }} />
      <Particulas frame={t * 30} centro={[0, 0, -3]} tam={[24, 5, 20]} n={300} tamanho={0.04} cor="#e8f0ea" seed={5} />
    </>
  );
};

// ============ A MINA DO FOLE ============
export const FOLE_L = 16;
export const FOLE_W = 11;
export const FOLE_Y = 1.2; // altura da tábua de baixo
const HINGE_Z = -FOLE_L / 2;
// forma da tábua (gota): ponta estreita em -z (bico), traseira larga e redonda em +z
function contorno(n: number): THREE.Vector2[] {
  const pts: THREE.Vector2[] = [];
  for (let i = 0; i < n; i++) {
    const a = (i / n) * Math.PI * 2;
    // parametrização: z = cos, x = sin, afinando para a frente
    const z = -Math.cos(a) * FOLE_L * 0.5;
    const k = (z / FOLE_L + 0.5); // 0 na frente, 1 atrás
    const w = FOLE_W * 0.5 * (0.15 + 0.85 * Math.pow(Math.sin(Math.PI * (0.1 + 0.55 * k)), 0.7));
    pts.push(new THREE.Vector2(Math.sin(a) * w, z));
  }
  return pts;
}
function tabuaGeo() {
  const c = contorno(64);
  const sh = new THREE.Shape(c.map((p) => new THREE.Vector2(p.x, -p.y)));
  const g = new THREE.ExtrudeGeometry(sh, { depth: 0.6, bevelEnabled: true, bevelSize: 0.12, bevelThickness: 0.12, bevelSegments: 2 });
  g.rotateX(-Math.PI / 2); // forma no plano XZ, espessura para +y
  const pos = g.attributes.position;
  const uv = g.attributes.uv;
  for (let i = 0; i < pos.count; i++) uv.setXY(i, pos.getX(i) / 3, pos.getZ(i) / 3);
  return g;
}

export function abertura(t: number, ritmo: number, reverso: number) {
  // ângulo da tábua de cima: respiração lenta
  const b = 0.5 + 0.5 * Math.sin(t * ritmo);
  return THREE.MathUtils.lerp(0.09, 0.33, reverso > 0 ? Math.min(1, 0.6 + reverso * 0.4) : b);
}

const Couro: React.FC<{ ang: number }> = ({ ang }) => {
  const N = 64,
    P = 7;
  const { geo, base } = useMemo(() => {
    const base = contorno(N);
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.BufferAttribute(new Float32Array(N * (P + 1) * 3), 3));
    const uv = new Float32Array(N * (P + 1) * 2);
    const idx: number[] = [];
    for (let k = 0; k <= P; k++)
      for (let i = 0; i < N; i++) {
        uv.set([i / N * 8, k / P], (k * N + i) * 2);
        if (k < P) {
          const a = k * N + i,
            b = k * N + ((i + 1) % N),
            c = (k + 1) * N + i,
            d = (k + 1) * N + ((i + 1) % N);
          idx.push(a, b, c, b, d, c);
        }
      }
    geo.setAttribute("uv", new THREE.BufferAttribute(uv, 2));
    geo.setIndex(idx);
    return { geo, base };
  }, []);
  const pos = geo.getAttribute("position") as THREE.BufferAttribute;
  const y0 = FOLE_Y + 0.6;
  for (let k = 0; k <= P; k++) {
    const s = k / P;
    const dobra = k % 2 === 0 ? 0 : 0.55;
    base.forEach((p, i) => {
      const dz = p.y - HINGE_Z;
      const ty = y0 + dz * Math.sin(ang);
      const tz = HINGE_Z + dz * Math.cos(ang);
      const nx = p.x,
        nz = p.y;
      const L = Math.hypot(nx, nz * 0.6) || 1;
      const ins = k === 0 || k === P ? 0 : (dobra - 0.25) * Math.min(1, dz / 3);
      const sc = 0.97;
      pos.setXYZ(i + k * N, nx * sc - (nx / L) * ins, THREE.MathUtils.lerp(y0, ty, s), THREE.MathUtils.lerp(p.y * sc, tz * sc, s) - ((nz * 0.6) / L) * ins);
    });
  }
  pos.needsUpdate = true;
  geo.computeVertexNormals();
  return (
    <mesh geometry={geo} castShadow receiveShadow>
      <meshStandardMaterial color="#6a3a22" roughness={0.75} side={THREE.DoubleSide} />
    </mesh>
  );
};

function chaveTex() {
  return canvasTex("cofreChave", 256, 256, (ctx, w, h) => {
    ctx.fillStyle = "#4a4c52";
    ctx.fillRect(0, 0, w, h);
    noise2(ctx, w, h);
    ctx.strokeStyle = "#c9a04a";
    ctx.lineWidth = 14;
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.arc(w * 0.32, h * 0.5, 32, 0, 7);
    ctx.moveTo(w * 0.32 + 32, h * 0.5);
    ctx.lineTo(w * 0.82, h * 0.5);
    ctx.moveTo(w * 0.7, h * 0.5);
    ctx.lineTo(w * 0.7, h * 0.64);
    ctx.moveTo(w * 0.8, h * 0.5);
    ctx.lineTo(w * 0.8, h * 0.6);
    ctx.stroke();
    ctx.strokeStyle = "#2a2a2e";
    ctx.lineWidth = 8;
    ctx.strokeRect(10, 10, w - 20, h - 20);
  });
}
function noise2(ctx: CanvasRenderingContext2D, w: number, h: number) {
  const r = rng(9);
  for (let i = 0; i < 500; i++) {
    ctx.fillStyle = `rgba(255,255,255,${0.06 * r()})`;
    ctx.fillRect(r() * w, r() * h, 3, 3);
  }
}

export const ALAVANCA_GRANDE = new THREE.Vector3(0, 0, FOLE_L / 2 + 4.2);
export const COFRE = new THREE.Vector3(13, 0, 7);
export const BICO = new THREE.Vector3(0, FOLE_Y + 0.9, HINGE_Z - 1.6);

export const Mina: React.FC<{
  t: number;
  ang: number; // abertura do fole
  alavanca: number; // ângulo da alavanca grande
  nevoa?: number; // 0..1 névoa no ar
  vortice?: number; // 0..1 névoa sendo sugada
  ouro?: number; // 0..1 luz de sol entrando (cura)
}> = ({ t, ang, alavanca, nevoa = 1, vortice = 0, ouro = 0 }) => {
  const m = useMemo(() => {
    const rocha = new THREE.MeshStandardMaterial({ color: "#8c7262", roughness: 0.95, flatShading: true });
    return {
      rocha,
      rochaDentro: new THREE.MeshStandardMaterial({ color: "#8a705e", roughness: 0.95, flatShading: true, side: THREE.BackSide }),
      chao: new THREE.MeshStandardMaterial({ map: dirtTex([30, 30]), color: "#a88a6c", roughness: 1 }),
      tabua: new THREE.MeshStandardMaterial({ map: plankTex([1, 1], 26), roughness: 0.85 }),
      ferro: new THREE.MeshStandardMaterial({ color: "#3b3634", metalness: 0.6, roughness: 0.45 }),
      latao: new THREE.MeshStandardMaterial({ color: "#c99a44", metalness: 0.85, roughness: 0.3 }),
      viga: new THREE.MeshStandardMaterial({ color: "#5a3a22", roughness: 0.85 }),
      cofre: new THREE.MeshStandardMaterial({ color: "#4a4c52", metalness: 0.6, roughness: 0.45 }),
      cofreFrente: new THREE.MeshStandardMaterial({ map: chaveTex(), metalness: 0.5, roughness: 0.45 }),
    };
  }, []);
  const geo = useMemo(() => {
    const tabua = tabuaGeo();
    // paredões da pedreira: cilindro deformado visto por dentro
    const paredao = new THREE.CylinderGeometry(44, 52, 34, 72, 10, true);
    const p = paredao.attributes.position;
    const r = rng(23);
    const off = Array.from({ length: 200 }, () => r());
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i),
        y = p.getY(i),
        z = p.getZ(i);
      const a = Math.atan2(z, x);
      const n = Math.sin(a * 7 + off[0] * 6) * 1.8 + Math.sin(a * 17 + y * 0.3) * 1.0 + Math.sin(y * 0.6 + a * 3) * 1.4 + Math.floor((y + 17) / 6) * 0.9;
      const k = 1 + n / 46;
      p.setXYZ(i, x * k, y, z * k);
    }
    paredao.computeVertexNormals();
    paredao.translate(0, 16, 0);
    // cano: do bico para trás, sobe o paredão e some
    const curve = new THREE.CatmullRomCurve3([
      BICO.clone(),
      new THREE.Vector3(0, FOLE_Y + 0.9, HINGE_Z - 6),
      new THREE.Vector3(1, 3, -22),
      new THREE.Vector3(2, 9, -38),
      new THREE.Vector3(3, 22, -44),
      new THREE.Vector3(3, 40, -52),
    ]);
    const cano = new THREE.TubeGeometry(curve, 120, 0.9, 14, false);
    const aneis: THREE.BufferGeometry[] = [];
    for (let k = 0.03; k < 0.99; k += 0.04) {
      const pt = curve.getPointAt(k);
      const tg = curve.getTangentAt(k);
      const ring = new THREE.TorusGeometry(1.0, 0.13, 6, 16);
      ring.lookAt(tg);
      ring.translate(pt.x, pt.y, pt.z);
      aneis.push(ring);
    }
    // pedras soltas
    const ps: THREE.BufferGeometry[] = [];
    for (let i = 0; i < 70; i++) {
      const a = r() * Math.PI * 2,
        d = 18 + r() * 24;
      const g = new THREE.DodecahedronGeometry(0.5 + r() * 2.2, 0);
      const px = Math.cos(a) * d,
        pz = Math.sin(a) * d;
      if (px > -10 && px < 18 && pz > 3 && pz < 36) continue; // área da ação (Lia, Téo, cofre)
      g.scale(1, 0.7, 1);
      g.translate(Math.cos(a) * d, 0.3, Math.sin(a) * d);
      ps.push(g);
    }
    return { tabua, paredao, cano, aneis: mergeGeometries(aneis)!, pedras: mergeGeometries(ps.map((g) => g.toNonIndexed()))! };
  }, []);
  // alavancas laterais (Ocos empurrando)
  const laterais: { s: number; z: number }[] = [];
  for (const s of [-1, 1]) for (const k of [0, 1, 2]) laterais.push({ s, z: -3 + k * 4 });
  const ritmo = Math.sin(t * 1.6);
  const sky = new THREE.Color("#4e4644").lerp(new THREE.Color("#ffc890"), ouro);
  const fogC = new THREE.Color("#5e5450").lerp(new THREE.Color("#f0c09a"), ouro);
  return (
    <>
      <AmbienteCor cor="#5e5046" forca={0.5} />
      <color attach="background" args={[sky.getStyle()]} />
      <fog attach="fog" args={[fogC.getStyle(), 25 + ouro * 40, 140 + ouro * 100]} />
      <hemisphereLight args={[ouro > 0 ? "#ffd8a8" : "#d8c0a8", "#2e2420", 0.75 + ouro * 0.4]} />
      <Sol pos={[25, 45, 30]} alvo={[0, 0, 2]} cor={ouro > 0 ? "#ffc77a" : "#ffc090"} i={1.8 + ouro * 2} tam={28} />
      {/* luz azul dos cristais e laranja das tochas */}
      <pointLight position={[COFRE.x, 2.5, COFRE.z]} color="#3ab8ff" intensity={30} distance={14} decay={2} />
      <mesh rotation={[-Math.PI / 2, 0, 0]} material={m.chao} receiveShadow>
        <circleGeometry args={[60, 64]} />
      </mesh>
      <mesh geometry={geo.paredao} material={m.rochaDentro} receiveShadow />
      <mesh geometry={geo.pedras} material={m.rocha} castShadow receiveShadow />
      {/* fole: tábua de baixo, couro, tábua de cima articulada no bico */}
      <group>
        <mesh geometry={geo.tabua} material={m.tabua} position={[0, FOLE_Y, 0]} castShadow receiveShadow />
        {/* pés */}
        {[
          [-3, 4],
          [3, 4],
          [0, -5],
        ].map(([x, z], i) => (
          <mesh key={i} position={[x, FOLE_Y / 2, z]} material={m.viga} castShadow>
            <boxGeometry args={[0.8, FOLE_Y, 0.8]} />
          </mesh>
        ))}
        <Couro ang={ang} />
        <group position={[0, FOLE_Y + 0.6, HINGE_Z]} rotation={[-ang, 0, 0]}>
          <mesh geometry={geo.tabua} material={m.tabua} position={[0, 0, -HINGE_Z]} castShadow receiveShadow />
          {/* puxador de trás + aros de ferro */}
          <mesh position={[0, 0.8, FOLE_L + 0.4]} material={m.viga} castShadow>
            <boxGeometry args={[1.2, 0.6, 2.4]} />
          </mesh>
          {[0.25, 0.55, 0.8].map((k) => (
            <mesh key={k} position={[0, 0.65, FOLE_L * k]} material={m.ferro} castShadow>
              <boxGeometry args={[FOLE_W * 0.9 * Math.sin(Math.PI * (0.2 + k * 0.7)), 0.12, 0.35]} />
            </mesh>
          ))}
        </group>
        {/* bico de latão */}
        <mesh position={[0, FOLE_Y + 0.9, HINGE_Z - 0.6]} rotation={[-Math.PI / 2, 0, 0]} material={m.latao} castShadow>
          <cylinderGeometry args={[0.8, 1.4, 2.4, 18]} />
        </mesh>
      </group>
      <mesh geometry={geo.cano} material={m.ferro} castShadow receiveShadow />
      <mesh geometry={geo.aneis} material={m.ferro} castShadow />
      {/* alavanca grande, na frente: empurrar para baixo levanta a tábua de cima */}
      <group position={ALAVANCA_GRANDE.toArray()}>
        <mesh position={[0, 1.3, 0]} material={m.viga} castShadow>
          <boxGeometry args={[0.7, 2.6, 0.7]} />
        </mesh>
        <group position={[0, 2.5, 0]} rotation={[alavanca, 0, 0]}>
          <mesh position={[0, 0, -0.8]} material={m.viga} castShadow>
            <boxGeometry args={[0.45, 0.45, 9.1]} />
          </mesh>
          {/* cabo transversal onde se empurra */}
          <mesh position={[0, 0, 3.6]} rotation={[0, 0, Math.PI / 2]} material={m.ferro} castShadow>
            <cylinderGeometry args={[0.12, 0.12, 2.6, 8]} />
          </mesh>
        </group>
      </group>
      {/* alavancas laterais */}
      {laterais.map(({ s, z }, i) => {
        const a = ritmo * 0.35 * (i % 2 ? -1 : 1);
        return (
          <group key={i} position={[s * 8.5, 0, z]}>
            <mesh position={[0, 1.3, 0]} material={m.viga} castShadow>
              <boxGeometry args={[0.5, 2.6, 0.5]} />
            </mesh>
            <group position={[0, 2.5, 0]} rotation={[0, 0, a * s]}>
              <mesh position={[s * 1.2, 0, 0]} material={m.viga} castShadow>
                <boxGeometry args={[5.2, 0.3, 0.3]} />
              </mesh>
            </group>
          </group>
        );
      })}
      {/* cofre do Guardião, cheio de cristal */}
      <group position={COFRE.toArray()} rotation={[0, -0.6, 0]}>
        <mesh position={[0, 1.2, 0]} material={m.cofre} castShadow receiveShadow>
          <boxGeometry args={[2.6, 2.4, 2.2]} />
        </mesh>
        <mesh position={[0, 1.2, 1.11]} material={m.cofreFrente}>
          <planeGeometry args={[2.2, 2.0]} />
        </mesh>
        <group position={[0, 2.4, 0]}>
          <Cristais n={14} seed={5} raio={1.1} alto={0.9} />
        </group>
        {[
          [-2.4, 0.5],
          [2.2, -0.6],
          [-1.5, 2.2],
          [1.6, 2],
        ].map(([x, z], i) => (
          <group key={i} position={[x, 0, z]}>
            <Cristais n={9} seed={10 + i} raio={0.8} alto={0.8} />
          </group>
        ))}
      </group>
      {/* cristais nos paredões */}
      {Array.from({ length: 12 }, (_, i) => {
        const a = (i / 12) * Math.PI * 2 + 0.3;
        return (
          <group key={i} position={[Math.cos(a) * 30, 0, Math.sin(a) * 30]}>
            <Cristais n={6} seed={30 + i} raio={1} alto={1.2} />
          </group>
        );
      })}
      {/* tochas */}
      {[
        [-12, 10],
        [12, 12],
        [-14, -6],
        [14, -4],
        [-5, 16],
        [6, 18],
      ].map(([x, z], i) => (
        <Lampiao key={i} pos={[x, 0, z]} luz={i < 4} />
      ))}
      {/* névoa no ar e saindo pelas juntas do fole */}
      {nevoa > 0 && (
        <>
          <Fumaca t={t} n={60} seed={71} cor="#a8a2a0" opacidade={0.55 * nevoa} tamanho={[4, 9]} modo={{ tipo: "deriva", centro: new THREE.Vector3(0, 4, 0), tam: new THREE.Vector3(60, 6, 50), vel: 0.4 }} />
          <Fumaca t={t} n={30} seed={72} cor="#b8b2ae" opacidade={0.7 * nevoa} tamanho={[1, 4]} modo={{ tipo: "jato", origem: BICO.clone().add(new THREE.Vector3(0, 0.4, -3)), dir: new THREE.Vector3(0, 0.6, -1).normalize(), vel: 2, abre: 1.5, vida: 3, sobe: 0.6 }} />
        </>
      )}
      {vortice > 0 && (
        <Fumaca
          t={t}
          n={280}
          seed={73}
          cor="#c4c0bc"
          opacidade={0.32}
          intensidade={vortice}
          tamanho={[3, 10]}
          modo={{ tipo: "vortice", centro: new THREE.Vector3(0, 6, 4), raio: 30, altura: 16, voltas: 1.6, vida: 2.6, alvo: BICO.clone().add(new THREE.Vector3(0, 0.3, -1.8)) }}
        />
      )}
      <Particulas frame={t * 30} centro={[0, 0, 6]} tam={[40, 14, 40]} n={500} tamanho={0.07} cor={ouro > 0 ? "#ffe2b0" : "#ffb070"} seed={8} />
    </>
  );
};
