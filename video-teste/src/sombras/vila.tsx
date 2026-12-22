// A vila de Pedra-Lume: praça dos lampiões, casas de pedra, ladeira, arco de saída,
// floresta em volta, penhasco com o Farol e os fios de luz descendo até a praça.
import * as THREE from "three";
import React, { useLayoutEffect, useMemo, useRef } from "react";
import { useThree } from "@react-three/fiber";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { cobbleTex, grassTex, roofTex, stoneBlockTex } from "../bussola/lib/tex";
import { makeSkyMaterial } from "../bussola/Mundo";
import { PRESETS, Pal, Preset } from "../bussola/lib/presets";
import { rng, V3 } from "../bussola/lib/util";
import { fachadaTex, pedraTex } from "./tex2";

export type { Preset };
export const PRACA = 17; // meia largura da praça
export const LAD_Z0 = -18; // começo da ladeira (norte)
export const LAD_INC = 0.16;
export const ladY = (z: number) => (z < LAD_Z0 ? (LAD_Z0 - z) * LAD_INC : 0);
export const ARCO = new THREE.Vector3(47, 0, 0);
export const FAROL = new THREE.Vector3(170, 40, -160);
export const FAROL_ALT = 22;
export const LAMPADA = FAROL.clone().add(new THREE.Vector3(0, FAROL_ALT + 2.2, 0));
export const CASA_NARA = new THREE.Vector3(0, 0, 21.5); // fachada virada para a praça (norte)

// ---------- céu, ambiente, luz ----------
const Ceu: React.FC<{ pal: Pal }> = ({ pal }) => {
  const m = useMemo(() => makeSkyMaterial(pal), [pal]);
  return (
    <mesh material={m} renderOrder={-10} frustumCulled={false}>
      <sphereGeometry args={[560, 32, 16]} />
    </mesh>
  );
};
const Ambiente: React.FC<{ pal: Pal }> = ({ pal }) => {
  const { gl, scene } = useThree();
  useLayoutEffect(() => {
    const s = new THREE.Scene();
    s.add(new THREE.Mesh(new THREE.SphereGeometry(10, 32, 16), makeSkyMaterial(pal)));
    const pm = new THREE.PMREMGenerator(gl);
    const rt = pm.fromScene(s, 0.02);
    scene.environment = rt.texture;
    scene.environmentIntensity = pal.env;
    pm.dispose();
    return () => rt.dispose();
  }, [gl, scene, pal]);
  return null;
};
export const Sol: React.FC<{ pal: Pal; alvo: V3; tam?: number; i?: number }> = ({ pal, alvo, tam = 26, i = 1 }) => {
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
    c.far = 400;
    c.updateProjectionMatrix();
    l.shadow.mapSize.set(2048, 2048);
    l.shadow.bias = -0.0004;
    l.shadow.normalBias = 0.03;
  }, [alvo, tam]);
  const p = pal.sunDir.clone().multiplyScalar(160).add(new THREE.Vector3(...alvo));
  return (
    <>
      <directionalLight ref={ref} position={p} color={pal.sunLight} intensity={pal.sunI * i} castShadow />
      <hemisphereLight args={[pal.hemiSky, pal.hemiGround, pal.hemiI]} />
      <directionalLight position={[-60, 25, 70]} color={pal.rim} intensity={pal.rimI} />
    </>
  );
};

// ---------- chão ----------
const Chao: React.FC = () => {
  const m = useMemo(() => {
    const grama = new THREE.MeshStandardMaterial({ map: grassTex([110, 110]), roughness: 0.95 });
    const praca = new THREE.MeshStandardMaterial({ map: cobbleTex([9, 9], [206, 186, 160]), roughness: 0.9 });
    const rua = new THREE.MeshStandardMaterial({ map: cobbleTex([2.5, 14], [196, 178, 154]), roughness: 0.9 });
    const ruaL = new THREE.MeshStandardMaterial({ map: cobbleTex([8, 2.5], [196, 178, 154]), roughness: 0.9 });
    const meioFio = new THREE.MeshStandardMaterial({ map: stoneBlockTex([12, 1]), roughness: 0.9 });
    return { grama, praca, rua, ruaL, meioFio };
  }, []);
  const ang = Math.atan(LAD_INC);
  const Lz = 75 + LAD_Z0; // comprimento horizontal da ladeira (até z=-75)
  const L = -Lz / Math.cos(ang);
  void L;
  const comp = (75 + LAD_Z0) / Math.cos(ang);
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.02, 0]} material={m.grama} receiveShadow>
        <circleGeometry args={[175, 64]} />
      </mesh>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.0, 0]} material={m.praca} receiveShadow>
        <planeGeometry args={[PRACA * 2 + 8, PRACA * 2 + 8]} />
      </mesh>
      {/* rua leste até o arco */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[(PRACA + 4 + ARCO.x + 10) / 2, 0.005, 0]} material={m.ruaL} receiveShadow>
        <planeGeometry args={[ARCO.x + 10 - PRACA - 4, 9]} />
      </mesh>
      {/* ladeira (norte, subindo) */}
      <mesh position={[0, ladY(-46.5) - 0.17, -46.5]} rotation={[ang, 0, 0]} material={m.rua} receiveShadow>
        <boxGeometry args={[9, 0.4, comp]} />
      </mesh>
      {/* encosta larga sob a ladeira (as casas sentam nela) */}
      <mesh position={[0, ladY(-46.5) - 6.25, -46.5]} rotation={[ang, 0, 0]} material={m.grama} receiveShadow>
        <boxGeometry args={[60, 12, comp]} />
      </mesh>
      {/* meio-fio em volta da praça */}
      {[-1, 1].map((s) => (
        <group key={s}>
          <mesh position={[0, 0.08, s * (PRACA + 4)]} material={m.meioFio} receiveShadow>
            <boxGeometry args={[PRACA * 2 + 8, 0.16, 0.4]} />
          </mesh>
        </group>
      ))}
    </group>
  );
};

// ---------- casas ----------
type Casa = { x: number; y: number; z: number; rot: number; w: number; d: number; and: number; est: number; tel: number; porta: boolean; seed: number };
const REBOCOS = ["#efe1c6", "#ead4a8", "#f0d6c4", "#dfe2d6", "#efe8d8"];
const PEDRAS: [number, number, number][] = [
  [176, 160, 140],
  [160, 150, 136],
  [184, 166, 150],
];
const MADEIRAS = ["#4f7a5a", "#3f5f86", "#8a3a2e", "#6a4a2e", "#2f6a6a"];
const TELHAS: [string, number, number, number][] = [
  ["tA", 12, 58, 44],
  ["tB", 8, 52, 38],
  ["tC", 18, 55, 48],
  ["tD", 355, 40, 36],
];
export const CASAS: Casa[] = (() => {
  const r = rng(303);
  const out: Casa[] = [];
  const mk = (x: number, y: number, z: number, rot: number, w: number, porta = true) =>
    out.push({ x, y, z, rot, w, d: 7 + r() * 1.5, and: r() > 0.4 ? 3 : 2, est: Math.floor(r() * 5), tel: Math.floor(r() * 4), porta, seed: Math.floor(r() * 999) });
  const fileira = (de: number, ate: number, fix: number, eixo: "x" | "z", rot: number, pula?: (c: number) => boolean) => {
    let c = de;
    while (c < ate) {
      const w = 6.2 + r() * 2.2;
      const m = c + w / 2;
      if (!pula || !pula(m)) {
        const dd = 7.5;
        if (eixo === "x") mk(m, 0, fix + Math.sign(fix) * dd / 2, rot, w - 0.15);
        else mk(fix + Math.sign(fix) * dd / 2, 0, m, rot, w - 0.15);
      }
      c += w;
    }
  };
  const B = PRACA + 4.4;
  // norte (deixa a ladeira), sul (casa da Nara no meio), oeste, leste (deixa a rua do arco)
  fileira(-B - 4, B + 4, -B, "x", 0, (m) => Math.abs(m) < 6);
  fileira(-B - 4, B + 4, B, "x", Math.PI, (m) => Math.abs(m) < 4.6);
  fileira(-B, B, -B, "z", Math.PI / 2);
  fileira(-B, B, B, "z", -Math.PI / 2, (m) => Math.abs(m) < 6.5);
  // casa da Nara: frente para a praça
  out.push({ x: CASA_NARA.x, y: 0, z: CASA_NARA.z + 3.75, rot: Math.PI, w: 8.4, d: 7.5, and: 2, est: 0, tel: 0, porta: true, seed: 777 });
  // rua leste
  for (const s of [-1, 1]) {
    let c = B + 1;
    while (c < ARCO.x - 4) {
      const w = 6 + r() * 2;
      mk(c + w / 2, 0, s * (4.5 + 3.75), s > 0 ? Math.PI : 0, w - 0.15);
      c += w;
    }
  }
  // ladeira: casas subindo dos dois lados
  for (const s of [-1, 1]) {
    let c = -B - 4;
    while (c > -78) {
      const w = 6 + r() * 1.8;
      const zc = c - w / 2;
      mk(s * (4.5 + 3.75), ladY(zc), zc, s > 0 ? -Math.PI / 2 : Math.PI / 2, w - 0.12);
      c -= w;
    }
  }
  return out;
})();

function telhadoGeo(w: number, d: number, rh: number) {
  const shape = new THREE.Shape();
  shape.moveTo(-w / 2 - 0.45, -0.1);
  shape.lineTo(0, rh);
  shape.lineTo(w / 2 + 0.45, -0.1);
  shape.lineTo(-w / 2 - 0.45, -0.1);
  const g = new THREE.ExtrudeGeometry(shape, { depth: d + 0.9, bevelEnabled: false });
  g.translate(0, 0, -(d + 0.9) / 2);
  const pos = g.attributes.position;
  const uv = g.attributes.uv;
  for (let i = 0; i < pos.count; i++) uv.setXY(i, pos.getZ(i) / 3.2, (pos.getY(i) + Math.abs(pos.getX(i)) * 0.6) / 2.6);
  return g;
}

export const Casas: React.FC<{ janela: number; pular?: number[] }> = ({ janela, pular }) => {
  const mats = useMemo(() => {
    const fach = new Map<string, THREE.MeshStandardMaterial>();
    const lado = REBOCOS.map((c, i) => new THREE.MeshStandardMaterial({ map: pedraTex(`lado${i}`, PEDRAS[i % 3], [2, 2]), roughness: 0.9, color: c }));
    const telhas = TELHAS.map(([k, h, s, l]) => {
      const t = roofTex(k, h, s, l);
      t.wrapS = t.wrapT = THREE.RepeatWrapping;
      return new THREE.MeshStandardMaterial({ map: t, roughness: 0.85 });
    });
    const chamine = new THREE.MeshStandardMaterial({ map: stoneBlockTex([1, 2]), roughness: 0.9 });
    const itens = CASAS.map((c) => {
      const k = `${c.est}-${c.and}-${c.porta}-${c.seed % 4}`;
      if (!fach.has(k)) {
        const t = fachadaTex(k, REBOCOS[c.est], PEDRAS[c.est % 3], MADEIRAS[c.seed % 5], c.and, c.porta, c.seed % 4);
        fach.set(k, new THREE.MeshStandardMaterial({ map: t.map, emissiveMap: t.emissive, emissive: new THREE.Color("#ffb060"), emissiveIntensity: 1, roughness: 0.9 }));
      }
      const h = c.and * 2.8 + 3; // 3 m enterrados (ladeira)
      return { body: new RoundedBoxGeometry(c.w, h, c.d, 2, 0.05), h, roof: telhadoGeo(c.w, c.d, c.w * 0.42), f: fach.get(k)! };
    });
    return { lado, telhas, chamine, itens };
  }, []);
  mats.itens.forEach((it) => (it.f.emissiveIntensity = janela));
  return (
    <group>
      {CASAS.map((c, i) => {
        if (pular?.includes(i)) return null;
        const it = mats.itens[i];
        const H = c.and * 2.8;
        const lado = mats.lado[c.est];
        // material por face: +x, -x, +y, -y, +z (frente), -z
        const ms = [lado, lado, lado, lado, it.f, lado];
        return (
          <group key={i} position={[c.x, c.y, c.z]} rotation={[0, c.rot, 0]}>
            <mesh position={[0, H - it.h / 2, 0]} geometry={it.body} material={ms} castShadow receiveShadow />
            <mesh position={[0, H, 0]} geometry={it.roof} material={mats.telhas[c.tel]} castShadow receiveShadow />
            <mesh position={[c.w * 0.26, H + c.w * 0.32, -c.d * 0.18]} material={mats.chamine} castShadow>
              <boxGeometry args={[0.7, c.w * 0.5, 0.7]} />
            </mesh>
          </group>
        );
      })}
    </group>
  );
};

// ---------- lampiões (luz fria do Farol) ----------
const ferro = new THREE.MeshStandardMaterial({ color: "#23252b", roughness: 0.45, metalness: 0.7 });
const vidroLuz = new THREE.MeshStandardMaterial({ color: "#eaf7ff", emissive: new THREE.Color("#bfe6ff"), emissiveIntensity: 3, roughness: 0.2 });
export const LAMPS: V3[] = (() => {
  const o: V3[] = [];
  const B = PRACA - 1;
  for (const [x, z] of [
    [-B, -B],
    [-B, 0],
    [-B, B],
    [B, -B],
    [B, B],
    [8, -B],
    [-8, B],
    [8, B],
    [B, -8],
    [B, 8],
    [-B, -8],
    [-B, 8],
  ])
    o.push([x, 0, z]);
  for (let x = 24; x < ARCO.x; x += 8) for (const s of [-1, 1]) o.push([x, 0, s * 3.6]);
  for (let z = -24; z > -76; z -= 9) for (const s of [-1, 1]) o.push([s * 3.6, ladY(z), z]);
  return o;
})();
export const Poste: React.FC<{ p: V3; brilho: number; luz?: number; alto?: number }> = ({ p, brilho, luz = 0, alto = 3.4 }) => (
  <group position={p}>
    <mesh position={[0, 0.2, 0]} material={ferro} castShadow>
      <cylinderGeometry args={[0.2, 0.26, 0.4, 8]} />
    </mesh>
    <mesh position={[0, alto / 2, 0]} material={ferro} castShadow>
      <cylinderGeometry args={[0.06, 0.09, alto, 8]} />
    </mesh>
    <group position={[0, alto + 0.25, 0]}>
      <mesh material={brilho > 0 ? vidroLuz : ferro}>
        <boxGeometry args={[0.34, 0.46, 0.34]} />
      </mesh>
      <mesh position={[0, 0.34, 0]} material={ferro} castShadow>
        <coneGeometry args={[0.32, 0.26, 4]} />
      </mesh>
      <mesh position={[0, -0.27, 0]} material={ferro}>
        <boxGeometry args={[0.4, 0.06, 0.4]} />
      </mesh>
      {luz > 0 && <pointLight color="#cfe8ff" intensity={luz * 9} distance={14} decay={2} />}
    </group>
  </group>
);
export const Lampioes: React.FC<{ brilho: number; luzes?: number[] }> = ({ brilho, luzes = [] }) => {
  vidroLuz.emissiveIntensity = brilho;
  return (
    <group>
      {LAMPS.map((p, i) => (
        <Poste key={i} p={p} brilho={brilho} luz={luzes.includes(i) ? 1 : 0} />
      ))}
      {/* lampião grande do centro (onde chegam os fios) */}
      <group>
        <mesh position={[0, 0.5, 0]} castShadow receiveShadow>
          <cylinderGeometry args={[1.6, 1.9, 1.0, 12]} />
          <meshStandardMaterial map={pedraTex("base", [180, 164, 146], [3, 1])} roughness={0.9} />
        </mesh>
        <mesh position={[0, 3.6, 0]} material={ferro} castShadow>
          <cylinderGeometry args={[0.16, 0.24, 6.2, 10]} />
        </mesh>
        {[0, 1, 2, 3].map((k) => {
          const a = (k / 4) * Math.PI * 2 + Math.PI / 4;
          return (
            <group key={k} rotation={[0, a, 0]}>
              <mesh position={[0.7, 6.2, 0]} rotation={[0, 0, 0.35]} material={ferro}>
                <boxGeometry args={[1.5, 0.1, 0.1]} />
              </mesh>
              <group position={[1.45, 6.0, 0]}>
                <mesh material={brilho > 0 ? vidroLuz : ferro}>
                  <boxGeometry args={[0.46, 0.62, 0.46]} />
                </mesh>
                <mesh position={[0, 0.44, 0]} material={ferro}>
                  <coneGeometry args={[0.42, 0.3, 4]} />
                </mesh>
              </group>
            </group>
          );
        })}
        <mesh position={[0, 7.1, 0]} material={ferro}>
          <sphereGeometry args={[0.3, 10, 8]} />
        </mesh>
      </group>
    </group>
  );
};

// ---------- arco de saída ----------
export const Arco: React.FC = () => {
  const m = useMemo(() => new THREE.MeshStandardMaterial({ map: pedraTex("arco", [168, 156, 140], [2, 3]), roughness: 0.9 }), []);
  const geo = useMemo(() => {
    const s = new THREE.Shape();
    s.moveTo(-6, 0);
    s.lineTo(6, 0);
    s.lineTo(6, 8.4);
    s.lineTo(-6, 8.4);
    s.lineTo(-6, 0);
    const h = new THREE.Path();
    h.moveTo(-3.4, 0);
    h.lineTo(-3.4, 4.6);
    h.absarc(0, 4.6, 3.4, Math.PI, 0, true);
    h.lineTo(3.4, 0);
    h.lineTo(-3.4, 0);
    s.holes.push(h);
    const g = new THREE.ExtrudeGeometry(s, { depth: 2.2, bevelEnabled: false });
    g.translate(0, 0, -1.1);
    const pos = g.attributes.position;
    const uv = g.attributes.uv;
    for (let i = 0; i < pos.count; i++) uv.setXY(i, (pos.getX(i) + pos.getZ(i)) / 4, pos.getY(i) / 4);
    return g;
  }, []);
  return (
    <group position={ARCO.toArray()} rotation={[0, Math.PI / 2, 0]}>
      <mesh geometry={geo} material={m} castShadow receiveShadow />
      <mesh position={[0, 8.7, 0]} material={m} castShadow>
        <boxGeometry args={[12.6, 0.6, 2.6]} />
      </mesh>
      {/* muro que continua para os lados */}
      {[-1, 1].map((s) => (
        <mesh key={s} position={[s * 16, 1.6, 0]} material={m} castShadow receiveShadow>
          <boxGeometry args={[20, 3.2, 1.4]} />
        </mesh>
      ))}
    </group>
  );
};

// ---------- árvores (floresta em volta) ----------
export function geoPinheiros(n: number, seed: number, area: (r: () => number) => [number, number] | null, esc = 1) {
  const r = rng(seed);
  const copa: THREE.BufferGeometry[] = [];
  const tronco: THREE.BufferGeometry[] = [];
  let k = 0;
  while (copa.length < n * 3 && k < n * 20) {
    k++;
    const p = area(r);
    if (!p) continue;
    const [x, z] = p;
    const s = (0.9 + r() * 0.9) * esc;
    const t = new THREE.CylinderGeometry(0.22 * s, 0.32 * s, 2.4 * s, 6);
    t.translate(x, 1.2 * s, z);
    tronco.push(t);
    for (let j = 0; j < 3; j++) {
      const c = new THREE.ConeGeometry((2.5 - j * 0.6) * s, (3.2 - j * 0.4) * s, 7);
      c.rotateY(r() * 3);
      c.translate(x, (2.6 + j * 1.6) * s, z);
      copa.push(c);
    }
  }
  const mg = (p: THREE.BufferGeometry[]) => mergeGeometries(p.map((q) => (q.index ? q.toNonIndexed() : q)))!;
  return { copa: mg(copa), tronco: mg(tronco) };
}
const verdeCopa = new THREE.MeshStandardMaterial({ color: "#3f6a3e", roughness: 0.9, flatShading: true });
const marromTronco = new THREE.MeshStandardMaterial({ color: "#4a3424", roughness: 0.95 });
const FlorestaLonge: React.FC<{ cor?: string }> = ({ cor }) => {
  const g = useMemo(
    () =>
      geoPinheiros(700, 41, (r) => {
        const a = r() * Math.PI * 2;
        const d = 52 + r() * 118;
        const x = Math.cos(a) * d,
          z = Math.sin(a) * d;
        if (Math.abs(z) < 7 && x > 0 && x < 60) return null; // estrada do arco
        if (Math.abs(x) < 9 && z < -40 && z > -90) return null; // topo da ladeira
        if (Math.hypot(x - FAROL.x, z - FAROL.z) < 60) return null;
        return [x, z];
      }),
    []
  );
  const m = useMemo(() => (cor ? new THREE.MeshStandardMaterial({ color: cor, roughness: 0.9, flatShading: true }) : verdeCopa), [cor]);
  return (
    <group>
      <mesh geometry={g.copa} material={m} castShadow receiveShadow />
      <mesh geometry={g.tronco} material={marromTronco} />
    </group>
  );
};
const Morros: React.FC = () => {
  const hs = useMemo(() => {
    const r = rng(81);
    return Array.from({ length: 22 }, () => {
      let a = r() * Math.PI * 2;
      // deixa o nordeste (penhasco e mar) livre
      if (Math.cos(a - -0.75) > 0.75) a += 1.6;
      const d = 210 + r() * 90;
      return { x: Math.cos(a) * d, z: Math.sin(a) * d, s: 45 + r() * 60, h: 0.35 + r() * 0.3 };
    });
  }, []);
  return (
    <group>
      {hs.map((h, i) => (
        <mesh key={i} position={[h.x, -2, h.z]} scale={[h.s, h.s * h.h, h.s]}>
          <sphereGeometry args={[1, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2]} />
          <meshStandardMaterial color="#6f8a5a" roughness={1} />
        </mesh>
      ))}
    </group>
  );
};

// ---------- penhasco, mar, Farol ----------
const Penhasco: React.FC = () => {
  const geo = useMemo(() => {
    const g = new THREE.CylinderGeometry(34, 52, FAROL.y, 18, 6, false);
    const p = g.attributes.position;
    const r = rng(9);
    const off = Array.from({ length: 64 }, () => r());
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i),
        y = p.getY(i),
        z = p.getZ(i);
      const a = Math.atan2(z, x);
      const n = 1 + 0.12 * Math.sin(a * 5 + off[0] * 6) + 0.08 * Math.sin(a * 11 + y * 0.2) + 0.05 * off[Math.floor(((a + Math.PI) / (2 * Math.PI)) * 63)];
      if (Math.abs(y) < FAROL.y / 2 - 0.01) p.setXYZ(i, x * n, y, z * n);
    }
    g.computeVertexNormals();
    g.translate(0, FAROL.y / 2, 0);
    return g;
  }, []);
  return (
    <group position={[FAROL.x + 8, 0, FAROL.z - 6]}>
      <mesh geometry={geo} castShadow receiveShadow>
        <meshStandardMaterial map={pedraTex("penhasco", [150, 138, 122], [10, 4], 110)} roughness={1} flatShading />
      </mesh>
      <mesh position={[0, FAROL.y + 0.12, 0]} rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <circleGeometry args={[44, 24]} />
        <meshStandardMaterial color="#6e8a52" roughness={1} />
      </mesh>
    </group>
  );
};
const Mar: React.FC<{ cor: string }> = ({ cor }) => (
  <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.6, 0]}>
    <planeGeometry args={[1400, 1400]} />
    <meshStandardMaterial color={cor} roughness={0.25} metalness={0.2} />
  </mesh>
);
const branco = new THREE.MeshStandardMaterial({ color: "#eeeef0", roughness: 0.7 });
const listra = new THREE.MeshStandardMaterial({ color: "#3a4660", roughness: 0.7 });
const vidroFarol = new THREE.MeshStandardMaterial({ color: "#dff2ff", transparent: true, opacity: 0.35, roughness: 0.05, metalness: 0.1 });
const lampFarol = new THREE.MeshStandardMaterial({ color: "#ffffff", emissive: new THREE.Color("#e6f6ff"), emissiveIntensity: 6 });
export const Farol: React.FC<{ lampada: number; ang: number; feixe: number }> = ({ lampada, ang, feixe }) => {
  lampFarol.emissiveIntensity = lampada;
  return (
    <group position={FAROL.toArray()}>
      {/* torre com faixas */}
      {Array.from({ length: 6 }, (_, k) => {
        const h = FAROL_ALT / 6;
        const r0 = 3.6 - (k / 6) * 1.2,
          r1 = 3.6 - ((k + 1) / 6) * 1.2;
        return (
          <mesh key={k} position={[0, h * (k + 0.5), 0]} material={k % 2 ? listra : branco} castShadow receiveShadow>
            <cylinderGeometry args={[r1, r0, h, 20]} />
          </mesh>
        );
      })}
      <mesh position={[0, 0.6, 0]} castShadow receiveShadow>
        <cylinderGeometry args={[5, 5.4, 1.2, 20]} />
        <meshStandardMaterial color="#9a9286" roughness={1} />
      </mesh>
      {/* galeria */}
      <mesh position={[0, FAROL_ALT + 0.2, 0]} material={listra} castShadow>
        <cylinderGeometry args={[3.4, 3.4, 0.4, 20]} />
      </mesh>
      {/* sala da lâmpada */}
      <mesh position={[0, FAROL_ALT + 2.2, 0]} material={vidroFarol}>
        <cylinderGeometry args={[2.0, 2.0, 3.4, 16, 1, true]} />
      </mesh>
      <mesh position={[0, FAROL_ALT + 2.2, 0]} material={lampFarol}>
        <sphereGeometry args={[1.0, 16, 12]} />
      </mesh>
      <mesh position={[0, FAROL_ALT + 4.6, 0]} material={listra} castShadow>
        <coneGeometry args={[2.4, 1.6, 16]} />
      </mesh>
      {/* feixes girando */}
      {feixe > 0 && (
        <group position={[0, FAROL_ALT + 2.2, 0]} rotation={[0, ang, 0]}>
          {[0, Math.PI].map((a) => (
            <group key={a} rotation={[0, a, 0]}>
              <group rotation={[0, 0, -Math.PI / 2 - 0.08]}>
                <mesh position={[0, 90, 0]} material={feixeMat(feixe)}>
                  <cylinderGeometry args={[16, 0.8, 180, 24, 1, true]} />
                </mesh>
              </group>
            </group>
          ))}
        </group>
      )}
    </group>
  );
};
const _feixe = new THREE.ShaderMaterial({
  uniforms: { k: { value: 1 } },
  vertexShader: "varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.0);}",
  fragmentShader: "uniform float k; varying vec2 vUv; void main(){ float a = pow(1.0 - vUv.y, 1.3) * (0.8 + 0.2*sin(vUv.x*6.2832*3.0)); gl_FragColor = vec4(vec3(0.8,0.92,1.0), a*0.32*k);}",
  transparent: true,
  depthWrite: false,
  blending: THREE.AdditiveBlending,
  side: THREE.DoubleSide,
  fog: false,
});
const feixeMat = (k: number) => {
  _feixe.uniforms.k.value = k;
  return _feixe;
};

// ---------- fios do Farol até a praça ----------
export const POSTES_FIO: V3[] = [
  [130, 0, -120],
  [92, 0, -84],
  [58, 0, -50],
  [28, 0, -22],
];
const madeiraPoste = new THREE.MeshStandardMaterial({ color: "#4a3626", roughness: 0.9 });
const fioMat = new THREE.MeshStandardMaterial({ color: "#151619", roughness: 0.6, metalness: 0.4 });
export const Fios: React.FC<{ brilho?: number }> = ({ brilho = 0 }) => {
  const geo = useMemo(() => {
    const pts: THREE.Vector3[] = [LAMPADA.clone().add(new THREE.Vector3(-2.2, -1.6, 2.2))];
    POSTES_FIO.forEach((p) => pts.push(new THREE.Vector3(p[0], 12, p[2])));
    pts.push(new THREE.Vector3(0, 7.1, 0));
    const parts: THREE.BufferGeometry[] = [];
    for (let i = 0; i < pts.length - 1; i++) {
      const a = pts[i],
        b = pts[i + 1];
      const curve = new THREE.CatmullRomCurve3(
        Array.from({ length: 9 }, (_, k) => {
          const t = k / 8;
          const p = a.clone().lerp(b, t);
          p.y -= Math.sin(Math.PI * t) * a.distanceTo(b) * 0.05;
          return p;
        })
      );
      parts.push(new THREE.TubeGeometry(curve, 40, 0.09, 5, false));
    }
    return mergeGeometries(parts)!;
  }, []);
  const m = useMemo(() => new THREE.MeshStandardMaterial({ color: "#151619", emissive: new THREE.Color("#9fd8ff"), emissiveIntensity: 0, roughness: 0.6 }), []);
  m.emissiveIntensity = brilho;
  return (
    <group>
      <mesh geometry={geo} material={brilho > 0 ? m : fioMat} />
      {POSTES_FIO.map((p, i) => (
        <group key={i} position={p}>
          <mesh position={[0, 6, 0]} material={madeiraPoste} castShadow>
            <cylinderGeometry args={[0.18, 0.24, 12, 8]} />
          </mesh>
          <mesh position={[0, 11.6, 0]} material={madeiraPoste}>
            <boxGeometry args={[2.2, 0.2, 0.2]} />
          </mesh>
        </group>
      ))}
    </group>
  );
};

// ---------- barracas da feira ----------
function toldoTex(a: string, b: string) {
  const c = document.createElement("canvas");
  c.width = c.height = 128;
  const ctx = c.getContext("2d")!;
  for (let i = 0; i < 8; i++) {
    ctx.fillStyle = i % 2 ? a : b;
    ctx.fillRect(i * 16, 0, 16, 128);
  }
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}
export const BARRACAS: { p: V3; r: number; cor: [string, string] }[] = [
  { p: [-9, 0, -7], r: 0.3, cor: ["#d9584a", "#f6efe0"] },
  { p: [-11, 0, 4], r: 1.4, cor: ["#3f7aa8", "#f6efe0"] },
  { p: [9, 0, 8], r: -2.5, cor: ["#5f8f4c", "#f6efe0"] },
];
export const Barracas: React.FC = () => {
  const m = useMemo(() => BARRACAS.map((b) => new THREE.MeshStandardMaterial({ map: toldoTex(b.cor[0], b.cor[1]), roughness: 0.8, side: THREE.DoubleSide })), []);
  return (
    <group>
      {BARRACAS.map((b, i) => (
        <group key={i} position={b.p} rotation={[0, b.r, 0]}>
          {[
            [-1.4, -0.8],
            [1.4, -0.8],
            [-1.4, 0.8],
            [1.4, 0.8],
          ].map(([x, z], k) => (
            <mesh key={k} position={[x, 1.2, z]} material={madeiraPoste} castShadow>
              <boxGeometry args={[0.12, 2.4, 0.12]} />
            </mesh>
          ))}
          <mesh position={[0, 2.5, 0]} rotation={[0.18, 0, 0]} material={m[i]} castShadow>
            <boxGeometry args={[3.2, 0.06, 2.2]} />
          </mesh>
          <mesh position={[0, 0.85, 0.2]} castShadow receiveShadow>
            <boxGeometry args={[2.9, 0.12, 1.1]} />
            <meshStandardMaterial color="#8a6a48" roughness={0.9} />
          </mesh>
          {Array.from({ length: 9 }, (_, k) => (
            <mesh key={`f${k}`} position={[-1.2 + (k % 5) * 0.6, 1.02, 0.0 + Math.floor(k / 5) * 0.4]} castShadow>
              <sphereGeometry args={[0.15, 8, 6]} />
              <meshStandardMaterial color={["#e8742e", "#d9443a", "#f2c14e", "#8ab04a"][(k + i) % 4]} roughness={0.6} />
            </mesh>
          ))}
        </group>
      ))}
    </group>
  );
};

// ---------- cena completa ----------
export type VilaProps = {
  frame: number;
  preset?: Preset;
  alvoSombra?: V3;
  tamSombra?: number;
  lampioes?: number; // brilho dos lampiões
  luzes?: number[]; // índices de lampiões com luz de verdade
  feixe?: number; // feixe do Farol (noite)
  feira?: boolean;
  floresta?: boolean;
  pularCasas?: number[];
  sol?: number;
  nevoa?: [string, number, number];
  fios?: number;
};
export const Vila: React.FC<VilaProps> = ({ frame, preset = "dia", alvoSombra = [0, 0, 0], tamSombra = 26, lampioes, luzes, feixe = 0, feira = false, floresta = true, pularCasas, sol = 1, nevoa, fios = 0 }) => {
  const pal = PRESETS[preset];
  const t = frame / 30;
  const brilho = lampioes ?? (preset === "noite" ? 4 : 1.4);
  return (
    <>
      <Ambiente pal={pal} />
      <fog attach="fog" args={nevoa ?? [pal.fog, pal.fogNear, pal.fogFar + 120]} />
      <Sol pal={pal} alvo={alvoSombra} tam={tamSombra} i={sol} />
      <Ceu pal={pal} />
      <Mar cor={preset === "noite" ? "#13213a" : "#3d7b94"} />
      <Morros />
      <Chao />
      <Casas janela={pal.janela * 1.1} pular={pularCasas} />
      <Lampioes brilho={brilho} luzes={luzes} />
      <Arco />
      {floresta && <FlorestaLonge cor={preset === "noite" ? "#24402e" : undefined} />}
      <Penhasco />
      <Farol lampada={preset === "noite" ? 9 : 3} ang={t * 0.9} feixe={feixe} />
      <Fios brilho={fios} />
      {feira && <Barracas />}
    </>
  );
};
