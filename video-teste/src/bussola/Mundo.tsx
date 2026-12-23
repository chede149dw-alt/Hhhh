// A vila em volta do Lago Sem Fundo, ao amanhecer (verde-água + pêssego).
import * as THREE from "three";
import React, { useLayoutEffect, useMemo, useRef } from "react";
import { useThree } from "@react-three/fiber";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { cobbleTex, grassTex, plankTex, roofTex, stoneBlockTex, timberTex, waterNormalTex, dirtTex } from "./lib/tex";
import { cabeloMultidao } from "./lib/cabelo";
import { faceTex, Expr } from "./lib/rosto";
import { rng } from "./lib/util";
import { PRESETS, Pal, Preset } from "./lib/presets";
import { Extras, ExtrasProps } from "./filme/vila";

export const LAGO_R = 28;
export const MARGEM_Y = 0.6;
export const DECK_Y = 1.0;
export const PIER_FIM = 14.2;

export const SOL = new THREE.Vector3(-0.7, 0.26, -0.66).normalize();
export const PALETA = {
  ceuTopo: new THREE.Color("#6f78c8"),
  ceuMeio: new THREE.Color("#e99ab4"),
  horizonte: new THREE.Color("#ffbe92"),
  sol: new THREE.Color("#ffd6a6"),
  nevoa: new THREE.Color("#e6a9a6"),
};

// ---------- céu ----------
const skyVert = `varying vec3 vDir; void main(){ vDir = normalize((modelMatrix*vec4(position,1.0)).xyz - cameraPosition); gl_Position = projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.0);} `;
const skyFrag = `uniform vec3 top; uniform vec3 mid; uniform vec3 hor; uniform vec3 sunCol; uniform vec3 sunDir; uniform float estrelas; varying vec3 vDir;
float h3(vec3 p){ p = fract(p*0.3183099+0.1); p *= 17.0; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
void main(){ vec3 d = normalize(vDir); float h = d.y;
 vec3 c = mix(hor, mid, smoothstep(-0.02, 0.2, h)); c = mix(c, top, smoothstep(0.16, 0.8, h));
 float s = max(dot(d, normalize(sunDir)), 0.0);
 c += sunCol * (pow(s, 6.0)*0.35 + pow(s, 64.0)*0.6) ;
 c = mix(c, hor*1.02, smoothstep(0.0, -0.15, h));
 if (estrelas > 0.0) {
   vec3 q = floor(d*260.0); float st = h3(q);
   float tw = step(0.9965, st) * smoothstep(0.02, 0.25, h);
   c += vec3(0.85,0.9,1.0) * tw * estrelas * (0.5 + 0.5*h3(q+3.1));
   c += sunCol * smoothstep(0.9993, 0.99955, s) * 1.4 * estrelas; // lua
 }
 gl_FragColor = vec4(c, 1.0);
 #include <colorspace_fragment>
}`;

export function makeSkyMaterial(pal: Pal = PRESETS.aurora) {
  return new THREE.ShaderMaterial({
    vertexShader: skyVert,
    fragmentShader: skyFrag,
    side: THREE.BackSide,
    depthWrite: false,
    fog: false,
    uniforms: {
      top: { value: new THREE.Color(pal.top) },
      mid: { value: new THREE.Color(pal.mid) },
      hor: { value: new THREE.Color(pal.hor) },
      sunCol: { value: new THREE.Color(pal.sunCol) },
      sunDir: { value: pal.sunDir },
      estrelas: { value: pal.estrelas },
    },
  });
}

export const Ceu: React.FC<{ pal: Pal }> = ({ pal }) => {
  const m = useMemo(() => makeSkyMaterial(pal), [pal]);
  return (
    <mesh material={m} renderOrder={-10} frustumCulled={false}>
      <sphereGeometry args={[480, 32, 16]} />
    </mesh>
  );
};

// Ambiente para reflexos (água, metal): o próprio céu num PMREM.
export const Ambiente: React.FC<{ pal: Pal }> = ({ pal }) => {
  const { gl, scene } = useThree();
  useLayoutEffect(() => {
    const s = new THREE.Scene();
    const m = new THREE.Mesh(new THREE.SphereGeometry(10, 32, 16), makeSkyMaterial(pal));
    s.add(m);
    const pm = new THREE.PMREMGenerator(gl);
    const rt = pm.fromScene(s, 0.02);
    scene.environment = rt.texture;
    scene.environmentIntensity = pal.env;
    pm.dispose();
    return () => {
      rt.dispose();
    };
  }, [gl, scene, pal]);
  return null;
};

// ---------- nuvens fofas ----------
export const Nuvens: React.FC<{ pal: Pal }> = ({ pal }) => {
  const { geo, mat } = useMemo(() => {
    const r = rng(101);
    const parts: THREE.BufferGeometry[] = [];
    for (let c = 0; c < 44; c++) {
      const a = r() * Math.PI * 2;
      const near = c >= 26;
      const dist = near ? 40 + r() * 110 : 170 + r() * 170;
      const cx = Math.cos(a) * dist,
        cz = Math.sin(a) * dist + (near ? 15 : 0),
        cy = near ? 38 + r() * 25 : 45 + r() * 70;
      const n = 5 + Math.floor(r() * 6);
      const scale = 7 + r() * 9;
      for (let i = 0; i < n; i++) {
        const g = new THREE.IcosahedronGeometry(scale * (0.55 + r() * 0.55), 4);
        g.scale(1, 0.72, 1);
        g.translate(cx + (i - n / 2) * scale * 0.8 + r() * 4, cy + r() * scale * 0.5, cz + (r() - 0.5) * scale);
        parts.push(g);
      }
    }
    const geo = mergeGeometries(parts.map((p) => (p.index ? p.toNonIndexed() : p)))!;
    // cor por vértice: lado do sol pêssego-rosado, sombra lilás, topo claro
    const nrm = geo.getAttribute("normal");
    const cols = new Float32Array(nrm.count * 3);
    const lav = new THREE.Color(pal.nuvem[0]),
      rosa = new THREE.Color(pal.nuvem[1]),
      pes = new THREE.Color(pal.nuvem[2]),
      c = new THREE.Color();
    const nv = new THREE.Vector3();
    for (let i = 0; i < nrm.count; i++) {
      nv.fromBufferAttribute(nrm, i);
      const sun = Math.max(0, nv.dot(pal.sunDir));
      const up = Math.max(0, nv.y);
      c.copy(lav).lerp(rosa, Math.min(1, up * 0.9 + sun * 0.5)).lerp(pes, Math.pow(sun, 1.5) * 0.9);
      cols.set([c.r, c.g, c.b], i * 3);
    }
    geo.setAttribute("color", new THREE.BufferAttribute(cols, 3));
    const mat = new THREE.MeshBasicMaterial({ vertexColors: true, fog: false });
    return { geo, mat };
  }, [pal]);
  return <mesh geometry={geo} material={mat} />;
};

// ---------- chão, margem, lago ----------
const Chao: React.FC<{ frame: number; pal: Pal }> = ({ frame, pal }) => {
  const grass = useMemo(() => new THREE.MeshStandardMaterial({ map: grassTex([90, 90]), roughness: 0.95 }), []);
  const shore = useMemo(() => new THREE.MeshStandardMaterial({ map: cobbleTex([60, 3.5]), roughness: 0.9 }), []);
  const lip = useMemo(() => new THREE.MeshStandardMaterial({ map: stoneBlockTex([30, 1]), roughness: 0.9 }), []);
  const nrm = useMemo(() => waterNormalTex([14, 14]), []);
  const water = useMemo(
    () =>
      new THREE.MeshStandardMaterial({
        color: "#66a3a3",
        roughness: 0.08,
        metalness: 0.05,
        normalMap: nrm,
        normalScale: new THREE.Vector2(0.35, 0.35),
        envMapIntensity: 1.05,
      }),
    [nrm]
  );
  water.color.set(pal.agua);
  const t = frame / 30;
  nrm.offset.set(t * 0.012, t * 0.008);
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, MARGEM_Y, 0]} material={grass} receiveShadow>
        <ringGeometry args={[LAGO_R + 6, 420, 96, 1]} />
      </mesh>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, MARGEM_Y + 0.01, 0]} material={shore} receiveShadow>
        <ringGeometry args={[LAGO_R, LAGO_R + 6.2, 128, 1]} />
      </mesh>
      <mesh position={[0, MARGEM_Y - 1.2, 0]} material={lip} receiveShadow>
        <cylinderGeometry args={[LAGO_R, LAGO_R, 2.4, 128, 1, true]} />
      </mesh>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]} material={water}>
        <circleGeometry args={[LAGO_R, 128]} />
      </mesh>
      {/* fundo escuro do lago (para não ver o vazio por baixo) */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -3, 0]}>
        <circleGeometry args={[LAGO_R, 64]} />
        <meshBasicMaterial color="#1c3048" />
      </mesh>
    </group>
  );
};

// ---------- píer ----------
const Pier: React.FC = () => {
  const deck = useMemo(() => new THREE.MeshStandardMaterial({ map: plankTex([1, 9]), roughness: 0.85 }), []);
  const post = useMemo(() => new THREE.MeshStandardMaterial({ color: "#5a3b22", roughness: 0.9 }), []);
  const len = LAGO_R + 3 - PIER_FIM;
  const zc = PIER_FIM + len / 2;
  const posts: [number, number][] = [];
  for (let z = PIER_FIM + 0.3; z < LAGO_R; z += 2.2) posts.push([-1.15, z], [1.15, z]);
  return (
    <group>
      <mesh position={[0, DECK_Y - 0.1, zc]} rotation={[0, Math.PI / 2, 0]} material={deck} castShadow receiveShadow>
        <boxGeometry args={[len, 0.2, 2.5]} />
      </mesh>
      {posts.map(([x, z], i) => (
        <mesh key={i} position={[x, DECK_Y - 1.6, z]} material={post} castShadow>
          <cylinderGeometry args={[0.13, 0.13, 3.2, 8]} />
        </mesh>
      ))}
      {/* postes de corda nas laterais (só do meio para trás, a ponta fica livre) */}
      {posts
        .filter((_, i) => i > 3)
        .map(([x, z], i) => (
          <mesh key={`r${i}`} position={[x, DECK_Y + 0.45, z]} material={post} castShadow>
            <cylinderGeometry args={[0.07, 0.08, 0.9, 6]} />
          </mesh>
        ))}
      {/* lampiões acesos nos dois lados do píer */}
      {posts
        .filter((_, i) => i > 1 && i % 4 < 2)
        .map(([x, z], i) => (
          <Lampiao key={`l${i}`} pos={[x * 1.05, DECK_Y, z]} luz={i < 4} />
        ))}
    </group>
  );
};

const lampFerro = new THREE.MeshStandardMaterial({ color: "#2b2420", roughness: 0.5, metalness: 0.6 });
const lampChama = new THREE.MeshStandardMaterial({ color: "#ffcf8a", emissive: new THREE.Color("#ffa046"), emissiveIntensity: 4.5 });
export const Lampiao: React.FC<{ pos: [number, number, number]; luz?: boolean }> = ({ pos, luz }) => (
  <group position={pos}>
    <mesh position={[0, 0.8, 0]} material={lampFerro} castShadow>
      <cylinderGeometry args={[0.04, 0.05, 1.6, 6]} />
    </mesh>
    <mesh position={[0, 1.62, 0]} material={lampFerro}>
      <coneGeometry args={[0.16, 0.14, 4]} />
    </mesh>
    <mesh position={[0, 1.44, 0]} material={lampChama}>
      <boxGeometry args={[0.15, 0.2, 0.15]} />
    </mesh>
    {[-1, 1].map((a) =>
      [-1, 1].map((b) => (
        <mesh key={`${a}${b}`} position={[a * 0.085, 1.44, b * 0.085]} material={lampFerro}>
          <boxGeometry args={[0.025, 0.24, 0.025]} />
        </mesh>
      ))
    )}
    {luz && <pointLight position={[0, 1.44, 0]} color="#ffa256" intensity={3.5} distance={7} decay={2} />}
  </group>
);

// ---------- casas enxaimel ----------
type Casa = { x: number; z: number; rot: number; w: number; d: number; h: number; floors: number; style: number; roof: number };
const CASAS: Casa[] = (() => {
  const r = rng(55);
  const out: Casa[] = [];
  const N = 26;
  for (let i = 0; i < N; i++) {
    const a = (i / N) * Math.PI * 2 + (r() - 0.5) * 0.08;
    const gap = Math.abs(Math.atan2(Math.sin(a), Math.cos(a)) - Math.PI / 2) < 0.12; // abertura atrás do píer (+z)
    if (gap) continue;
    const dist = 42 + r() * 4;
    const floors = r() > 0.45 ? 3 : 2;
    out.push({
      x: Math.cos(a) * dist,
      z: Math.sin(a) * dist,
      rot: -a - Math.PI / 2,
      w: 6.5 + r() * 2.5,
      d: 6 + r() * 1.5,
      h: floors * 2.7,
      floors,
      style: Math.floor(r() * 3),
      roof: Math.floor(r() * 3),
    });
    if (r() > 0.4) {
      const d2 = 54 + r() * 8;
      const a2 = a + (r() - 0.5) * 0.1;
      const f2 = r() > 0.5 ? 3 : 2;
      out.push({ x: Math.cos(a2) * d2, z: Math.sin(a2) * d2, rot: -a2 - Math.PI / 2, w: 7 + r() * 2, d: 6, h: f2 * 2.7, floors: f2, style: Math.floor(r() * 3), roof: Math.floor(r() * 3) });
    }
  }
  return out;
})();

const ESTILOS = [
  ["creme", "#efe1c2", "#4a2c18"],
  ["ocre", "#ead09c", "#56331c"],
  ["rosado", "#efd2bf", "#4b2a1d"],
] as const;
const TELHADOS = [
  ["terracota", 12, 52, 42],
  ["ardosia", 215, 14, 34],
  ["vinho", 355, 38, 34],
] as const;

function roofGeo(w: number, d: number, rh: number) {
  const shape = new THREE.Shape();
  shape.moveTo(-w / 2 - 0.5, 0);
  shape.lineTo(0, rh);
  shape.lineTo(w / 2 + 0.5, 0);
  shape.lineTo(-w / 2 - 0.5, 0);
  const g = new THREE.ExtrudeGeometry(shape, { depth: d + 1.0, bevelEnabled: false });
  g.translate(0, 0, -(d + 1.0) / 2);
  // UV simples por posição para as telhas
  const pos = g.attributes.position;
  const uv = g.attributes.uv;
  for (let i = 0; i < pos.count; i++) uv.setXY(i, pos.getZ(i) / 4, (pos.getY(i) + Math.abs(pos.getX(i)) * 0.6) / 3);
  return g;
}

const Casas: React.FC<{ janela: number }> = ({ janela }) => {
  const mats = useMemo(() => {
    const walls = ESTILOS.map(([k, p, b]) => {
      const t2 = timberTex(`${k}2`, p, b, 2);
      const t3 = timberTex(`${k}3`, p, b, 3);
      const mk = (t: { map: THREE.Texture; emissive: THREE.Texture }) =>
        new THREE.MeshStandardMaterial({ map: t.map, emissiveMap: t.emissive, emissive: new THREE.Color("#ffb060"), emissiveIntensity: 1.4, roughness: 0.9 });
      return { 2: mk(t2), 3: mk(t3) } as Record<number, THREE.MeshStandardMaterial>;
    });
    const roofs = TELHADOS.map(([k, h, s, l]) => {
      const t = roofTex(k, h, s, l);
      t.wrapS = t.wrapT = THREE.RepeatWrapping;
      return new THREE.MeshStandardMaterial({ map: t, roughness: 0.85 });
    });
    const chim = new THREE.MeshStandardMaterial({ map: stoneBlockTex([1, 2]), roughness: 0.9 });
    const geos = CASAS.map((c) => ({ body: new RoundedBoxGeometry(c.w, c.h, c.d, 2, 0.06), roof: roofGeo(c.w, c.d, c.w * 0.55) }));
    return { walls, roofs, chim, geos };
  }, []);
  mats.walls.forEach((w) => [2, 3].forEach((k) => (w[k].emissiveIntensity = janela)));
  return (
    <group>
      {CASAS.map((c, i) => {
        const rh = c.w * 0.55;
        return (
          <group key={i} position={[c.x, MARGEM_Y, c.z]} rotation={[0, c.rot, 0]}>
            <mesh position={[0, c.h / 2, 0]} geometry={mats.geos[i].body} material={mats.walls[c.style][c.floors]} castShadow receiveShadow />
            <mesh position={[0, c.h, 0]} geometry={mats.geos[i].roof} material={mats.roofs[c.roof]} castShadow receiveShadow />
            <mesh position={[c.w * 0.25, c.h + rh * 0.7, -c.d * 0.2]} material={mats.chim} castShadow>
              <boxGeometry args={[0.8, rh * 0.9, 0.8]} />
            </mesh>
          </group>
        );
      })}
    </group>
  );
};

// ---------- árvores, morros ----------
const Arvores: React.FC = () => {
  const { pine, leaf, trunk } = useMemo(() => {
    const r = rng(71);
    const pineParts: THREE.BufferGeometry[] = [];
    const leafParts: THREE.BufferGeometry[] = [];
    const trunkParts: THREE.BufferGeometry[] = [];
    for (let i = 0; i < 170; i++) {
      const a = r() * Math.PI * 2;
      const d = 66 + r() * 120;
      const x = Math.cos(a) * d,
        z = Math.sin(a) * d;
      const s = 0.8 + r() * 0.9;
      const tr = new THREE.CylinderGeometry(0.25 * s, 0.35 * s, 2.2 * s, 6);
      tr.translate(x, MARGEM_Y + 1.1 * s, z);
      trunkParts.push(tr);
      if (r() > 0.4) {
        for (let k = 0; k < 3; k++) {
          const c = new THREE.ConeGeometry((2.6 - k * 0.65) * s, (3 - k * 0.4) * s, 7);
          c.translate(x, MARGEM_Y + (2.6 + k * 1.6) * s, z);
          pineParts.push(c);
        }
      } else {
        const b = new THREE.IcosahedronGeometry(2.4 * s, 1);
        b.translate(x, MARGEM_Y + 3.6 * s, z);
        leafParts.push(b);
        const b2 = new THREE.IcosahedronGeometry(1.7 * s, 1);
        b2.translate(x + 1.2 * s, MARGEM_Y + 3.0 * s, z + 0.5 * s);
        leafParts.push(b2);
      }
    }
    const m = (p: THREE.BufferGeometry[]) => {
      const g = mergeGeometries(p.map((q) => (q.index ? q.toNonIndexed() : q)));
      g.computeVertexNormals();
      return g;
    };
    return { pine: m(pineParts), leaf: m(leafParts), trunk: m(trunkParts) };
  }, []);
  return (
    <group>
      <mesh geometry={pine} castShadow receiveShadow>
        <meshStandardMaterial color="#3d6847" roughness={0.9} flatShading />
      </mesh>
      <mesh geometry={leaf} castShadow receiveShadow>
        <meshStandardMaterial color="#6f9447" roughness={0.9} flatShading />
      </mesh>
      <mesh geometry={trunk} castShadow>
        <meshStandardMaterial color="#5a3b22" roughness={0.9} />
      </mesh>
    </group>
  );
};

const Morros: React.FC = () => {
  const hills = useMemo(() => {
    const r = rng(81);
    return Array.from({ length: 14 }, () => {
      const a = r() * Math.PI * 2;
      const d = 200 + r() * 110;
      return { x: Math.cos(a) * d, z: Math.sin(a) * d, s: 50 + r() * 60, h: 0.25 + r() * 0.25 };
    });
  }, []);
  return (
    <group>
      {hills.map((h, i) => (
        <mesh key={i} position={[h.x, MARGEM_Y - 2, h.z]} scale={[h.s, h.s * h.h, h.s]}>
          <sphereGeometry args={[1, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2]} />
          <meshStandardMaterial color="#7f9663" roughness={1} />
        </mesh>
      ))}
    </group>
  );
};

// ---------- bandeirinhas ----------
const Bandeirinhas: React.FC = () => {
  const geo = useMemo(() => {
    const parts: THREE.BufferGeometry[] = [];
    const lines: [THREE.Vector3, THREE.Vector3][] = [
      [new THREE.Vector3(-1.4, 4.4, LAGO_R + 0.6), new THREE.Vector3(1.4, 4.4, LAGO_R + 0.6)],
      [new THREE.Vector3(-1.4, 4.4, LAGO_R + 0.6), new THREE.Vector3(-9, 4.0, LAGO_R + 4.5)],
      [new THREE.Vector3(1.4, 4.4, LAGO_R + 0.6), new THREE.Vector3(9, 4.0, LAGO_R + 4.5)],
      [new THREE.Vector3(-1.2, 3.4, 22), new THREE.Vector3(1.2, 3.4, 22)],
    ];
    const colors = ["#e45b4b", "#f2c14e", "#4fa3c9", "#6fbf73", "#f08bb0"];
    let k = 0;
    for (const [a, b] of lines) {
      const n = Math.max(6, Math.round(a.distanceTo(b) / 0.55));
      for (let i = 0; i < n; i++) {
        const t = (i + 0.5) / n;
        const p = a.clone().lerp(b, t);
        p.y -= Math.sin(t * Math.PI) * 0.6;
        const g = new THREE.BufferGeometry();
        const dir = b.clone().sub(a).normalize().multiplyScalar(0.2);
        const v = new Float32Array([p.x - dir.x, p.y, p.z - dir.z, p.x + dir.x, p.y, p.z + dir.z, p.x, p.y - 0.45, p.z]);
        g.setAttribute("position", new THREE.BufferAttribute(v, 3));
        const c = new THREE.Color(colors[k++ % colors.length]);
        g.setAttribute("color", new THREE.BufferAttribute(new Float32Array([c.r, c.g, c.b, c.r, c.g, c.b, c.r, c.g, c.b]), 3));
        g.computeVertexNormals();
        parts.push(g);
      }
    }
    return mergeGeometries(parts);
  }, []);
  return (
    <group>
      <mesh geometry={geo}>
        <meshStandardMaterial vertexColors side={THREE.DoubleSide} roughness={0.8} />
      </mesh>
      {[
        [-1.4, LAGO_R + 0.6],
        [1.4, LAGO_R + 0.6],
        [-1.2, 22],
        [1.2, 22],
      ].map(([x, z], i) => (
        <mesh key={i} position={[x, (DECK_Y + 4.4) / 2, z]} castShadow>
          <cylinderGeometry args={[0.08, 0.1, 4.4 - DECK_Y + 0.6, 6]} />
          <meshStandardMaterial color="#5a3b22" />
        </mesh>
      ))}
    </group>
  );
};

// ---------- multidão (instanciada) ----------
export type Pessoa = { x: number; y: number; z: number; rot: number; shirt: THREE.Color; skin: THREE.Color; hair: THREE.Color; pants: THREE.Color; s: number; ph: number };
const SHIRTS = ["#b8574a", "#d9a441", "#4f7fa8", "#6c9a52", "#8a5a9c", "#d0c3a4", "#9b4436", "#3f6b72", "#c97f3a"];
const SKINS = ["#e7b07a", "#d99a68", "#c78456", "#f0c393", "#a8693f"];
const HAIRS = ["#2b1a10", "#4a2a16", "#6b3a1f", "#1b1b1b", "#a36a2c", "#d9c08a"];
export const PESSOAS: Pessoa[] = (() => {
  const r = rng(91);
  const out: Pessoa[] = [];
  const add = (x: number, y: number, z: number, rot: number) =>
    out.push({
      x,
      y,
      z,
      rot,
      shirt: new THREE.Color(SHIRTS[Math.floor(r() * SHIRTS.length)]),
      skin: new THREE.Color(SKINS[Math.floor(r() * SKINS.length)]),
      hair: new THREE.Color(HAIRS[Math.floor(r() * HAIRS.length)]),
      pants: new THREE.Color(["#4b3a2a", "#3d4a5c", "#5b4632", "#2f3a2f"][Math.floor(r() * 4)]),
      s: 0.92 + r() * 0.16,
      ph: r() * 6.28,
    });
  // margem perto do píer
  for (let i = 0; i < 230; i++) {
    const a = Math.PI / 2 + (r() - 0.5) * 1.9;
    const d = LAGO_R + 0.8 + r() * 5;
    const x = Math.cos(a) * d,
      z = Math.sin(a) * d;
    if (Math.abs(x) < 1.9 && z > LAGO_R - 1) continue;
    add(x, MARGEM_Y, z, Math.atan2(-x, -z) + (r() - 0.5) * 0.5);
  }
  // resto da margem, mais espaçado
  for (let i = 0; i < 120; i++) {
    const a = r() * Math.PI * 2;
    if (Math.abs(Math.atan2(Math.sin(a - Math.PI / 2), Math.cos(a - Math.PI / 2))) < 1.0) continue;
    const d = LAGO_R + 1 + r() * 4;
    const x = Math.cos(a) * d,
      z = Math.sin(a) * d;
    add(x, MARGEM_Y, z, Math.atan2(-x, -z) + (r() - 0.5) * 0.5);
  }
  // no píer, atrás dos personagens principais
  for (let i = 0; i < 26; i++) {
    const z = 19.2 + r() * 8.5;
    const x = (r() - 0.5) * 1.9;
    add(x, DECK_Y, z, Math.PI + (r() - 0.5) * 0.6);
  }
  return out;
})();

const ZERO = new THREE.Matrix4().makeScale(0, 0, 0);
const ROSTOS_MULTIDAO: Expr[] = [
  { olhos: "feliz", boca: "sorriso", sob: "normal" },
  { olhos: "normal", boca: "aberta", sob: "alta" },
  { olhos: "normal", boca: "sorriso", sob: "normal" },
  { olhos: "bolinha", boca: "o", sob: "alta" },
];
const Multidao: React.FC<{ frame: number }> = ({ frame }) => {
  const parts = useMemo(() => {
    const g = (w: number, h: number, d: number) => new RoundedBoxGeometry(w, h, d, 2, 0.06);
    const m = () => new THREE.MeshStandardMaterial({ roughness: 0.8 });
    const dict = (pairs: [string, THREE.InstancedMesh][]) => {
      const o: Record<string, THREE.InstancedMesh> = {};
      for (const [k, val] of pairs) o[k] = val;
      return o;
    };
    return {
      legs: new THREE.InstancedMesh(g(1.96, 2, 1), m(), PESSOAS.length),
      torso: new THREE.InstancedMesh(g(2, 2, 1), m(), PESSOAS.length),
      armL: new THREE.InstancedMesh(g(0.98, 2, 0.98), m(), PESSOAS.length),
      armR: new THREE.InstancedMesh(g(0.98, 2, 0.98), m(), PESSOAS.length),
      head: new THREE.InstancedMesh(g(1.25, 1.2, 1.25), m(), PESSOAS.length),
      ...dict(
        [0, 1, 2].map((t): [string, THREE.InstancedMesh] => [
          `hair${t}`,
          new THREE.InstancedMesh(
            cabeloMultidao(t, 30 + t),
            new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6, side: THREE.DoubleSide }),
            PESSOAS.length
          ),
        ])
      ),
      ...dict(
        ROSTOS_MULTIDAO.map((e, t): [string, THREE.InstancedMesh] => [
          `face${t}`,
          new THREE.InstancedMesh(
            new THREE.PlaneGeometry(1.16, 1.12),
            new THREE.MeshStandardMaterial({ map: faceTex(e), transparent: true, roughness: 0.6, polygonOffset: true, polygonOffsetFactor: -2 }),
            PESSOAS.length
          ),
        ])
      ),
    } as Record<string, THREE.InstancedMesh>;
  }, []);
  const ref = useRef<THREE.Group>(null);
  useLayoutEffect(() => {
    const M = new THREE.Matrix4();
    const T = new THREE.Matrix4();
    const R = new THREE.Matrix4();
    const S = new THREE.Matrix4();
    PESSOAS.forEach((p, i) => {
      const t = frame / 30;
      const bob = Math.max(0, Math.sin(t * 5 + p.ph)) * 0.08; // pulinhos de festa
      const wave = Math.sin(t * 6 + p.ph) * 0.5;
      const base = new THREE.Matrix4().compose(
        new THREE.Vector3(p.x, p.y + bob * 0.3, p.z),
        new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), p.rot),
        new THREE.Vector3(0.3 * p.s, 0.3 * p.s, 0.3 * p.s)
      );
      const put = (im: THREE.InstancedMesh, x: number, y: number, z: number, rx = 0, pivotY = 0) => {
        T.makeTranslation(x, y, z);
        R.makeRotationX(rx);
        S.makeTranslation(0, -pivotY, 0);
        M.copy(base).multiply(T).multiply(R).multiply(S);
        im.setMatrixAt(i, M);
      };
      put(parts.legs, 0, 1, 0);
      put(parts.torso, 0, 3, 0);
      const up = i % 5 === 0;
      put(parts.armL, -1.5, 3.9, 0, up ? -2.6 + wave * 0.4 : 0, 0.9);
      put(parts.armR, 1.5, 3.9, 0, i % 7 === 0 ? -2.8 - wave * 0.4 : 0, 0.9);
      put(parts.head, 0, 4.66, 0);
      // cabelo: um dos três estilos (os outros ficam escondidos com escala zero)
      const tipo = [0, 1, 0, 2, 1, 0][i % 6];
      for (let t = 0; t < 3; t++) {
        if (t === tipo) put(parts[`hair${t}`], 0, 4.66, 0);
        else parts[`hair${t}`].setMatrixAt(i, ZERO);
        parts[`hair${t}`].setColorAt(i, p.hair);
      }
      const rosto = (i * 7) % ROSTOS_MULTIDAO.length;
      for (let t = 0; t < ROSTOS_MULTIDAO.length; t++) {
        if (t === rosto) put(parts[`face${t}`], 0, 4.66, 0.628);
        else parts[`face${t}`].setMatrixAt(i, ZERO);
      }
      parts.legs.setColorAt(i, p.pants);
      parts.torso.setColorAt(i, p.shirt);
      parts.armL.setColorAt(i, p.shirt);
      parts.armR.setColorAt(i, p.shirt);
      parts.head.setColorAt(i, p.skin);
    });
    Object.values(parts).forEach((im) => {
      im.instanceMatrix.needsUpdate = true;
      if (im.instanceColor) im.instanceColor.needsUpdate = true;
      im.castShadow = true;
      im.receiveShadow = true;
      im.frustumCulled = false;
    });
  }, [frame, parts]);
  return (
    <group ref={ref}>
      {Object.entries(parts).map(([k, im]) => (
        <primitive key={k} object={im} />
      ))}
    </group>
  );
};

// ---------- luzes ----------
const Luzes: React.FC<{ pal: Pal; alvo: [number, number, number] }> = ({ pal, alvo }) => {
  const sun = useRef<THREE.DirectionalLight>(null);
  useLayoutEffect(() => {
    const l = sun.current!;
    l.target.position.set(...alvo);
    l.target.updateMatrixWorld();
    const c = l.shadow.camera as THREE.OrthographicCamera;
    c.left = -45;
    c.right = 45;
    c.top = 45;
    c.bottom = -45;
    c.near = 1;
    c.far = 260;
    c.updateProjectionMatrix();
    l.shadow.mapSize.set(4096, 4096);
    l.shadow.bias = -0.0004;
    l.shadow.normalBias = 0.03;
    l.shadow.radius = 3;
  }, [alvo]);
  const p = pal.sunDir.clone().multiplyScalar(120).add(new THREE.Vector3(...alvo));
  return (
    <>
      <directionalLight ref={sun} position={p} color={pal.sunLight} intensity={pal.sunI} castShadow />
      <hemisphereLight args={[pal.hemiSky, pal.hemiGround, pal.hemiI]} />
      {/* contraluz do lado oposto ao sol (recorte nas bordas) */}
      <directionalLight position={[60, 25, 70]} color={pal.rim} intensity={pal.rimI} />
    </>
  );
};

export type MundoProps = { frame: number; preset?: Preset; multidao?: boolean; festa?: boolean; nuvens?: boolean; alvoSombra?: [number, number, number] } & ExtrasProps;
export const Mundo: React.FC<MundoProps> = ({ frame, preset = "aurora", multidao = true, festa = true, nuvens = true, alvoSombra = [0, 0, 18], ...extras }) => {
  const pal = PRESETS[preset];
  return (
    <>
      <Ambiente pal={pal} />
      <fog attach="fog" args={[pal.fog, pal.fogNear, pal.fogFar]} />
      <Luzes pal={pal} alvo={alvoSombra} />
      <Ceu pal={pal} />
      {nuvens && <Nuvens pal={pal} />}
      <Morros />
      <Chao frame={frame} pal={pal} />
      <Pier />
      <Casas janela={pal.janela} />
      <Arvores />
      {festa && <Bandeirinhas />}
      {multidao && <Multidao frame={frame} />}
      <Extras frame={frame} pal={pal} preset={preset} {...extras} />
    </>
  );
};

// terra batida na entrada do píer (pequeno detalhe)
export const _dirt = dirtTex;
