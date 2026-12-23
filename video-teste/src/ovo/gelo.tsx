// Cenários do filme 4: vila de Gelonorte, Montanha dos Ovos (ninho de cristal com runas), lago congelado,
// céu de pôr do sol / noite com aurora, neve e brasas no ar.
import * as THREE from "three";
import React, { useLayoutEffect, useMemo, useRef } from "react";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { canvasTex, plankTex } from "../bussola/lib/tex";
import { rng, V3, clamp } from "../bussola/lib/util";
import { PRESETS, Pal } from "../bussola/lib/presets";
import { Ceu, Ambiente } from "../bussola/Mundo";
import { Sol } from "../sombras/vila";
import { M } from "./feras";

// ---------------- luz / céu ----------------
const n3 = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z).normalize();
export const PAL_TARDE: Pal = { ...PRESETS.dourado, top: "#2a3a9a", mid: "#d86a8a", hor: "#ffa050", sunDir: n3(-0.6, 0.16, -0.78), fog: "#c88a9a", fogNear: 60, fogFar: 320, sunLight: "#ffa460", sunI: 3.2, hemiSky: "#c8a8e8", hemiGround: "#5a6aa8", hemiI: 0.62 };
export const PAL_NOITE: Pal = { ...PRESETS.noite, top: "#050a24", mid: "#122a4a", hor: "#2a4a6a", sunDir: n3(0.4, 0.5, -0.75), sunCol: "#cfe6ff", fog: "#1a2a48", fogNear: 50, fogFar: 260, sunLight: "#9fc0ff", sunI: 1.9, hemiSky: "#7a9ae0", hemiGround: "#2a3458", hemiI: 1.25, estrelas: 1 };
export const PAL_VERMELHA: Pal = { ...PAL_NOITE, top: "#1a0410", mid: "#4a0e20", hor: "#8a2a2a", fog: "#3a1420", sunLight: "#ff8a8a", hemiSky: "#a84a5a", estrelas: 0.6 };
export const PAL_ESCURO: Pal = { ...PAL_NOITE, top: "#000004", mid: "#02040c", hor: "#060a18", fog: "#04060e", sunI: 0.6, hemiI: 0.5, estrelas: 1.2 };
export const Luzes: React.FC<{ pal: Pal; alvo?: V3; tam?: number; i?: number; nevoa?: [string, number, number] }> = ({ pal, alvo = [0, 0, 0], tam = 24, i = 1, nevoa }) => (
  <>
    <Ambiente pal={pal} />
    <fog attach="fog" args={nevoa ?? [pal.fog, pal.fogNear, pal.fogFar]} />
    <Sol pal={pal} alvo={alvo} tam={tam} i={i} />
    <Ceu pal={pal} />
    {/* contraluz forte (rim light) */}
    <directionalLight position={[pal.sunDir.x * -60, 30, pal.sunDir.z * -60]} color={pal.rim ?? "#ffffff"} intensity={0.9 * i} />
  </>
);

// ---------------- aurora boreal (cortinas animadas) ----------------
const auroraVert = `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`;
const auroraFrag = `
uniform float t, forca, suga; uniform vec3 c1, c2;
varying vec2 vUv;
float h(float x){ return fract(sin(x*127.1)*43758.5); }
void main(){
  float x = vUv.x * 18.0;
  float onda = sin(x*0.9 + t*0.6) * 0.5 + sin(x*2.3 - t*0.9)*0.25 + sin(x*5.1 + t*1.7)*0.1;
  float raios = pow(abs(sin(x*7.0 + sin(x*1.3+t)*2.0)), 3.0);
  float y = vUv.y;
  float base = smoothstep(0.0, 0.18, y) * (1.0 - smoothstep(0.45 + onda*0.2, 1.0, y));
  float a = base * (0.45 + 0.55*raios) * forca * (1.0 - suga);
  vec3 col = mix(c1, c2, smoothstep(0.15, 0.85, y));
  gl_FragColor = vec4(col * 2.2, a * 0.85);
}`;
export const Aurora: React.FC<{ t: number; forca?: number; vermelha?: number; suga?: number; centro?: V3; raio?: number }> = ({ t, forca = 1, vermelha = 0, suga = 0, centro = [0, 0, 0], raio = 170 }) => {
  const mats = useMemo(
    () =>
      [0, 1, 2].map(
        () =>
          new THREE.ShaderMaterial({
            vertexShader: auroraVert,
            fragmentShader: auroraFrag,
            transparent: true,
            depthWrite: false,
            blending: THREE.AdditiveBlending,
            side: THREE.DoubleSide,
            fog: false,
            uniforms: { t: { value: 0 }, forca: { value: 1 }, suga: { value: 0 }, c1: { value: new THREE.Color() }, c2: { value: new THREE.Color() } },
          })
      ),
    []
  );
  const geo = useMemo(() => {
    // cortina curva (arco de ~140° atrás da cena)
    const segs = 80;
    const g = new THREE.PlaneGeometry(1, 1, segs, 1);
    const p = g.getAttribute("position");
    for (let i = 0; i < p.count; i++) {
      const u = p.getX(i) + 0.5,
        v = p.getY(i) + 0.5;
      const a = -Math.PI * 0.85 + u * Math.PI * 0.7;
      p.setXYZ(i, Math.cos(a), v, Math.sin(a));
    }
    g.computeVertexNormals();
    return g;
  }, []);
  const verde = new THREE.Color("#3dff9a"),
    roxo = new THREE.Color("#9a5aff"),
    verm = new THREE.Color("#ff2a3a"),
    vinho = new THREE.Color("#ff6a2a");
  mats.forEach((m, k) => {
    m.uniforms.t.value = t + k * 3.1;
    m.uniforms.forca.value = forca * (1 - k * 0.2);
    m.uniforms.suga.value = suga;
    (m.uniforms.c1.value as THREE.Color).copy(verde).lerp(verm, vermelha);
    (m.uniforms.c2.value as THREE.Color).copy(roxo).lerp(vinho, vermelha);
  });
  if (forca <= 0.001 || suga >= 0.999) return null;
  return (
    <group position={centro}>
      {mats.map((m, k) => (
        <mesh key={k} geometry={geo} material={m} scale={[raio * (1 + k * 0.12), 70 - k * 10, raio * (1 + k * 0.12)]} position={[0, 40 + k * 6, 0]} rotation={[0, k * 0.4 - 0.2, 0]} frustumCulled={false} />
      ))}
    </group>
  );
};

// ---------------- partículas ----------------
// neve caindo (pequenos flocos)
export const Neve: React.FC<{ c: V3; tam: [number, number, number]; t: number; n?: number; vel?: number; op?: number; seed?: number; vento?: number }> = ({ c, tam, t, n = 900, vel = 0.9, op = 0.9, seed = 3, vento = 0.4 }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  const base = useMemo(() => {
    const r = rng(seed);
    return Array.from({ length: n }, () => [r() - 0.5, r(), r() - 0.5, 0.6 + r() * 0.8, r() * 6] as const);
  }, [n, seed]);
  const mat = useMemo(() => new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, depthWrite: false }), []);
  mat.opacity = op;
  useLayoutEffect(() => {
    const im = ref.current!;
    const m = new THREE.Matrix4(),
      q = new THREE.Quaternion(),
      p = new THREE.Vector3(),
      s = new THREE.Vector3();
    for (let i = 0; i < n; i++) {
      const b = base[i];
      const y = ((((b[1] * tam[1] - t * vel * b[3]) % tam[1]) + tam[1]) % tam[1]) + c[1];
      p.set(c[0] + b[0] * tam[0] + Math.sin(t * 0.8 + b[4]) * 0.3 + t * vento * 0.3, y, c[2] + b[2] * tam[2] + Math.cos(t * 0.7 + b[4]) * 0.3);
      const k = 0.018 * b[3];
      s.set(k, k, k);
      m.compose(p, q, s);
      im.setMatrixAt(i, m);
    }
    im.instanceMatrix.needsUpdate = true;
  });
  return (
    <instancedMesh ref={ref} args={[undefined, mat, n]} frustumCulled={false}>
      <icosahedronGeometry args={[1, 0]} />
    </instancedMesh>
  );
};
// brasas / poeira dourada subindo
export const Brasas: React.FC<{ c: V3; tam: [number, number, number]; t: number; n?: number; cor?: string; vel?: number; seed?: number; tamanho?: number }> = ({ c, tam, t, n = 160, cor = "#ffb84a", vel = 0.6, seed = 7, tamanho = 0.03 }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  const base = useMemo(() => {
    const r = rng(seed);
    return Array.from({ length: n }, () => [r() - 0.5, r(), r() - 0.5, 0.5 + r(), r() * 6] as const);
  }, [n, seed]);
  const mat = useMemo(() => new THREE.MeshBasicMaterial({ color: cor, transparent: true, depthWrite: false, toneMapped: false, blending: THREE.AdditiveBlending }), [cor]);
  mat.color.set(cor).multiplyScalar(3);
  useLayoutEffect(() => {
    const im = ref.current!;
    const m = new THREE.Matrix4(),
      q = new THREE.Quaternion(),
      p = new THREE.Vector3(),
      s = new THREE.Vector3();
    for (let i = 0; i < n; i++) {
      const b = base[i];
      const u = (((b[1] + (t * vel * b[3]) / tam[1]) % 1) + 1) % 1;
      p.set(c[0] + b[0] * tam[0] + Math.sin(t * 1.3 + b[4]) * 0.4, c[1] + u * tam[1], c[2] + b[2] * tam[2] + Math.cos(t * 1.1 + b[4]) * 0.4);
      const k = tamanho * b[3] * Math.sin(u * Math.PI);
      s.set(k, k * 1.6, k);
      m.compose(p, q, s);
      im.setMatrixAt(i, m);
    }
    im.instanceMatrix.needsUpdate = true;
  });
  return (
    <instancedMesh ref={ref} args={[undefined, mat, n]} frustumCulled={false}>
      <octahedronGeometry args={[1, 0]} />
    </instancedMesh>
  );
};

// ---------------- runas no chão ----------------
const tRunas = (cor: string) =>
  canvasTex(`o-runas-${cor}`, 1024, 1024, (ctx, w, h) => {
    ctx.clearRect(0, 0, w, h);
    ctx.translate(w / 2, h / 2);
    ctx.strokeStyle = cor;
    ctx.fillStyle = cor;
    ctx.shadowColor = cor;
    ctx.shadowBlur = 18;
    const R = w * 0.47;
    for (const [rr, lw] of [
      [1, 10],
      [0.9, 5],
      [0.62, 8],
      [0.55, 3],
      [0.3, 6],
    ] as [number, number][]) {
      ctx.lineWidth = lw;
      ctx.beginPath();
      ctx.arc(0, 0, R * rr, 0, Math.PI * 2);
      ctx.stroke();
    }
    // runas entre os anéis
    const r = rng(41);
    ctx.lineWidth = 6;
    for (let i = 0; i < 24; i++) {
      const a = (i / 24) * Math.PI * 2;
      ctx.save();
      ctx.rotate(a);
      ctx.translate(0, -R * 0.95);
      ctx.beginPath();
      for (let k = 0; k < 3; k++) {
        ctx.moveTo((r() - 0.5) * 30, (r() - 0.5) * 24);
        ctx.lineTo((r() - 0.5) * 30, (r() - 0.5) * 24);
      }
      ctx.stroke();
      ctx.restore();
    }
    // estrela de 8 pontas no meio
    ctx.lineWidth = 5;
    for (let i = 0; i < 8; i++) {
      const a = (i / 8) * Math.PI * 2,
        b = ((i + 3) / 8) * Math.PI * 2;
      ctx.beginPath();
      ctx.moveTo(Math.cos(a) * R * 0.6, Math.sin(a) * R * 0.6);
      ctx.lineTo(Math.cos(b) * R * 0.6, Math.sin(b) * R * 0.6);
      ctx.stroke();
    }
    for (let i = 0; i < 12; i++) {
      const a = (i / 12) * Math.PI * 2;
      ctx.beginPath();
      ctx.arc(Math.cos(a) * R * 0.76, Math.sin(a) * R * 0.76, 14, 0, 7);
      ctx.fill();
    }
  });
export const Runas: React.FC<{ p: V3; raio: number; giro: number; forca?: number; cor?: string; rot?: V3 }> = ({ p, raio, giro, forca = 1, cor = "#ffd36a", rot }) => {
  const mat = useMemo(() => new THREE.MeshBasicMaterial({ map: tRunas("#ffffff"), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -4 }), []);
  mat.color.set(cor).multiplyScalar(1.3 * forca);
  if (forca <= 0.01) return null;
  return (
    <group position={p} rotation={rot}>
      <mesh rotation={[-Math.PI / 2, 0, giro]} material={mat}>
        <planeGeometry args={[raio * 2, raio * 2]} />
      </mesh>
      <mesh rotation={[-Math.PI / 2, 0, -giro * 0.7]} position={[0, 0.01, 0]} scale={0.55} material={mat}>
        <planeGeometry args={[raio * 2, raio * 2]} />
      </mesh>
      <pointLight position={[0, 0.8, 0]} color={cor} intensity={5 * forca} distance={raio * 2} decay={2} />
    </group>
  );
};

// ---------------- fogo ----------------
const chamaM = (k: number) => M("#ffd27a", 0.3, ["#ff9a2a", "#ffb84a", "#fff0a0"][k], [3, 4, 6][k]);
export const Chama: React.FC<{ t: number; s?: number; luz?: number }> = ({ t, s = 1, luz = 1 }) => (
  <group scale={s}>
    {[0, 1, 2].map((k) => (
      <mesh key={k} position={[Math.sin(t * 11 + k) * 0.03, 0.12 + k * 0.05, 0]} scale={[1 - k * 0.3, 1 + 0.3 * Math.sin(t * 14 + k * 2), 1 - k * 0.3]} material={chamaM(k)}>
        <coneGeometry args={[0.14, 0.42, 7]} />
      </mesh>
    ))}
    {luz > 0 && <pointLight position={[0, 0.4, 0]} color="#ffa04a" intensity={(8 + Math.sin(t * 17) * 1.5) * luz} distance={7} decay={2} />}
  </group>
);
export const Fogueira: React.FC<{ t: number; s?: number }> = ({ t, s = 1 }) => (
  <group scale={s}>
    {[0, 1, 2, 3].map((k) => (
      <mesh key={k} position={[0, 0.08, 0]} rotation={[0, (k * Math.PI) / 4, Math.PI / 2 - 0.25]} material={M("#5a3a22", 0.9)} castShadow>
        <cylinderGeometry args={[0.06, 0.07, 0.7, 6]} />
      </mesh>
    ))}
    {Array.from({ length: 8 }, (_, k) => (
      <mesh key={`p${k}`} position={[Math.cos(k) * 0.42, 0.05, Math.sin(k) * 0.42]} material={M("#6a6a70", 0.9)} castShadow>
        <dodecahedronGeometry args={[0.09, 0]} />
      </mesh>
    ))}
    <group position={[0, 0.05, 0]} scale={2.2}>
      <Chama t={t} luz={1.0} />
    </group>
  </group>
);
export const Tocha: React.FC<{ t: number; luz?: number }> = ({ t, luz = 1 }) => (
  <group>
    <mesh position={[0, 0.9, 0]} material={M("#5a3a22", 0.9)} castShadow>
      <cylinderGeometry args={[0.04, 0.05, 1.8, 6]} />
    </mesh>
    <mesh position={[0, 1.82, 0]} material={M("#3a2a20", 0.9)}>
      <cylinderGeometry args={[0.09, 0.06, 0.16, 8]} />
    </mesh>
    <group position={[0, 1.88, 0]} scale={0.9}>
      <Chama t={t} luz={luz} />
    </group>
  </group>
);

// ---------------- vila ----------------
const tNeve = () =>
  canvasTex(
    "o-neve",
    512,
    512,
    (ctx, w, h) => {
      ctx.fillStyle = "#dfe8f4";
      ctx.fillRect(0, 0, w, h);
      const r = rng(51);
      for (let i = 0; i < 4000; i++) {
        const v = r();
        ctx.fillStyle = v > 0.5 ? `rgba(255,255,255,${0.5 * r()})` : `rgba(140,170,210,${0.12 * r()})`;
        ctx.fillRect(r() * w, r() * h, 1 + r() * 3, 1 + r() * 3);
      }
      ctx.strokeStyle = "rgba(150,180,220,0.12)";
      ctx.lineWidth = 8;
      for (let i = 0; i < 10; i++) {
        ctx.beginPath();
        const y = r() * h;
        for (let x = 0; x <= w; x += 8) ctx.lineTo(x, y + Math.sin(x * 0.02 + i) * 10);
        ctx.stroke();
      }
    },
    { repeat: [30, 30] }
  );
let _neveMat: THREE.MeshStandardMaterial | null = null;
export const neveMat = () => (_neveMat ??= new THREE.MeshStandardMaterial({ map: tNeve(), roughness: 0.75, color: "#e8eef8" }));
export const Chao: React.FC<{ raio?: number }> = ({ raio = 400 }) => (
  <mesh rotation={[-Math.PI / 2, 0, 0]} material={neveMat()} receiveShadow>
    <circleGeometry args={[raio, 64]} />
  </mesh>
);
// montanhas ao redor (cones baixos com topo nevado)
let _mont: THREE.BufferGeometry | null = null;
function geoMontanhas() {
  if (_mont) return _mont;
  const r = rng(61);
  const parts: THREE.BufferGeometry[] = [];
  for (let i = 0; i < 18; i++) {
    const a = (i / 18) * Math.PI * 2 + r() * 0.2;
    const d = 230 + r() * 90;
    const hgt = 70 + r() * 90;
    const g = new THREE.ConeGeometry(55 + r() * 35, hgt, 7, 4);
    const p = g.getAttribute("position");
    const cols: number[] = [];
    for (let k = 0; k < p.count; k++) {
      const y = p.getY(k);
      if (y < hgt / 2 - 1) {
        p.setX(k, p.getX(k) * (1 + (r() - 0.5) * 0.25));
        p.setZ(k, p.getZ(k) * (1 + (r() - 0.5) * 0.25));
      }
      const neve = (y + hgt / 2) / hgt > 0.55 ? 1 : 0;
      const c = neve ? [0.95, 0.97, 1] : [0.42, 0.48, 0.6];
      cols.push(...c);
    }
    g.setAttribute("color", new THREE.Float32BufferAttribute(cols, 3));
    g.translate(Math.cos(a) * d, hgt / 2 - 4, Math.sin(a) * d);
    parts.push(g.toNonIndexed());
  }
  parts.forEach((p) => p.deleteAttribute("uv"));
  _mont = mergeGeometries(parts)!;
  _mont.computeVertexNormals();
  return _mont;
}
export const Montanhas: React.FC = () => (
  <mesh geometry={geoMontanhas()} frustumCulled={false}>
    <meshStandardMaterial vertexColors roughness={0.9} flatShading />
  </mesh>
);
type Casa = { x: number; z: number; r: number; w: number; d: number; h: number; cor: string };
export const CASAS: Casa[] = (() => {
  const r = rng(71);
  const out: Casa[] = [];
  const cores = ["#8a5a3a", "#9a6a42", "#7a4a2e", "#a8744a", "#6a4a3a"];
  // anel de casas em volta da praça (raio ~13), aberto para o lago (norte, -z)
  for (let i = 0; i < 11; i++) {
    const a = -0.5 + (i / 10) * (Math.PI + 1.0);
    const R = 13 + r() * 2.5;
    out.push({ x: Math.cos(a) * R, z: Math.sin(a) * R, r: -a - Math.PI / 2, w: 4.2 + r() * 1.6, d: 3.6 + r() * 1.2, h: 2.6 + r() * 1.2, cor: cores[i % cores.length] });
  }
  for (let i = 0; i < 10; i++) {
    const a = -0.3 + r() * (Math.PI + 0.6);
    const R = 22 + r() * 10;
    out.push({ x: Math.cos(a) * R, z: Math.sin(a) * R, r: -a - Math.PI / 2, w: 4 + r() * 2, d: 3.5 + r() * 1.5, h: 2.5 + r() * 1.5, cor: cores[(i + 2) % cores.length] });
  }
  return out;
})();
const triangulo = (meia: number, alt: number) => {
  const sh = new THREE.Shape();
  sh.moveTo(-meia, 0);
  sh.lineTo(meia, 0);
  sh.lineTo(0, alt);
  sh.closePath();
  return sh;
};
const CasaM: React.FC<{ c: Casa; janela: number; gelo?: number }> = ({ c, janela, gelo = 0 }) => {
  const mats = useMemo(() => {
    const pt = plankTex([c.w / 1.2, c.h / 1.2], 30);
    return { parede: new THREE.MeshStandardMaterial({ map: pt, color: c.cor, roughness: 0.85 }) };
  }, [c]);
  const tel = c.d * 0.62;
  return (
    <group position={[c.x, 0, c.z]} rotation={[0, c.r, 0]}>
      <mesh position={[0, c.h / 2, 0]} material={mats.parede} castShadow receiveShadow>
        <boxGeometry args={[c.w, c.h, c.d]} />
      </mesh>
      {/* telhado em duas águas, com neve por cima */}
      {[-1, 1].map((s) => (
        <group key={s}>
          <mesh position={[0, c.h + tel * 0.34, s * c.d * 0.33]} rotation={[s * 0.7, 0, 0]} scale={[c.w * 1.12, 1, 1]} material={M("#3a2a24", 0.9)} castShadow receiveShadow>
            <boxGeometry args={[1, 0.14, c.d * 0.62]} />
          </mesh>
          <mesh position={[0, c.h + tel * 0.34 + 0.13, s * c.d * 0.33 + s * 0.06]} rotation={[s * 0.7, 0, 0]} scale={[c.w * 1.1, 1, 1]} material={neveMat()} castShadow receiveShadow>
            <boxGeometry args={[1, 0.16, c.d * 0.6]} />
          </mesh>
        </group>
      ))}
      {/* empena (triângulos de madeira na frente e atrás) */}
      {[-1, 1].map((s) => (
        <mesh key={`e${s}`} position={[s * c.w * 0.5, c.h, 0]} rotation={[0, (s * Math.PI) / 2, 0]} material={mats.parede}>
          <shapeGeometry args={[triangulo(c.d * 0.5, tel * 0.68)]} />
        </mesh>
      ))}
      {/* porta e janelas quentes */}
      <mesh position={[0, 0.9, c.d / 2 + 0.01]} material={M("#4a2e1a", 0.9)}>
        <planeGeometry args={[0.9, 1.8]} />
      </mesh>
      {[-1, 1].map((s) => (
        <mesh key={s} position={[s * c.w * 0.3, c.h * 0.6, c.d / 2 + 0.01]} material={M("#ffd28a", 0.4, "#ffb050", janela)}>
          <planeGeometry args={[0.7, 0.6]} />
        </mesh>
      ))}
      {/* chaminé */}
      <mesh position={[c.w * 0.3, c.h + tel * 0.9, -c.d * 0.15]} material={M("#6a6a70", 0.9)} castShadow>
        <boxGeometry args={[0.5, 1.2, 0.5]} />
      </mesh>
      {/* casca de gelo (congelada) */}
      {gelo > 0.01 && (
        <mesh position={[0, ((c.h + tel) * gelo) / 2, 0]} scale={[c.w * 1.12, (c.h + tel * 0.9) * gelo, c.d * 1.12]} renderOrder={4}>
          <boxGeometry args={[1, 1, 1]} />
          <meshPhysicalMaterial color="#bfefff" roughness={0.05} transparent opacity={0.45} emissive="#3fa8ff" emissiveIntensity={0.3} clearcoat={1} depthWrite={false} />
        </mesh>
      )}
    </group>
  );
};
// bandeirinhas penduradas entre dois pontos
export const Bandeirinhas: React.FC<{ a: V3; b: V3; n?: number }> = ({ a, b, n = 14 }) => {
  const cores = ["#e8433a", "#f2c12e", "#2f7fd8", "#3fae7a", "#ffffff"];
  return (
    <group>
      {Array.from({ length: n }, (_, i) => {
        const u = (i + 0.5) / n;
        const x = a[0] + (b[0] - a[0]) * u,
          z = a[2] + (b[2] - a[2]) * u,
          y = a[1] + (b[1] - a[1]) * u - Math.sin(u * Math.PI) * 0.8;
        const ang = Math.atan2(b[2] - a[2], b[0] - a[0]);
        return (
          <mesh key={i} position={[x, y - 0.22, z]} rotation={[0, -ang, Math.PI]} material={M(cores[i % 5], 0.8)}>
            <coneGeometry args={[0.18, 0.4, 3, 1]} />
          </mesh>
        );
      })}
    </group>
  );
};
export const PRACA: V3 = [0, 0, 0];
export const LAGO = { c: [0, 0, -40] as V3, r: 32 };
export const TOCHAS: V3[] = [
  [-6, 0, 4],
  [6, 0, 4],
  [-9, 0, -4],
  [9, 0, -4],
  [-3, 0, 9],
  [3, 0, 9],
];
// lago congelado com rachadura animada (racha: 0..1 da margem até o centro)
const tRacha = () =>
  canvasTex("o-racha-lago", 1024, 1024, (ctx, w, h) => {
    ctx.fillStyle = "#000";
    ctx.fillRect(0, 0, w, h);
    const r = rng(81);
    ctx.strokeStyle = "#fff";
    ctx.lineCap = "round";
    const galho = (x: number, y: number, a: number, len: number, lw: number, d: number) => {
      if (d > 4 || lw < 1) return;
      let px = x,
        py = y;
      for (let k = 0; k < 10; k++) {
        a += (r() - 0.5) * 0.5;
        const nx = px + Math.cos(a) * len,
          ny = py + Math.sin(a) * len;
        ctx.lineWidth = lw;
        ctx.beginPath();
        ctx.moveTo(px, py);
        ctx.lineTo(nx, ny);
        ctx.stroke();
        px = nx;
        py = ny;
        if (r() < 0.25) galho(px, py, a + (r() > 0.5 ? 0.9 : -0.9), len * 0.6, lw * 0.6, d + 1);
      }
    };
    galho(w * 0.5, h * 0.98, -Math.PI / 2, 50, 12, 0);
    galho(w * 0.5, h * 0.5, 0.3, 40, 8, 1);
    galho(w * 0.5, h * 0.5, Math.PI - 0.3, 40, 8, 1);
  });
export const Lago: React.FC<{ t: number; racha?: number; buraco?: number; brilho?: number }> = ({ t, racha = 0, buraco = 0, brilho = 1 }) => {
  const mats = useMemo(
    () => ({
      gelo: new THREE.MeshStandardMaterial({ color: "#a8d8f0", roughness: 0.3, metalness: 0.1, envMapIntensity: 1.2 }),
      racha: new THREE.MeshBasicMaterial({ alphaMap: tRacha(), transparent: true, depthWrite: false, toneMapped: false, color: new THREE.Color(1.2, 2.6, 4) }),
      agua: new THREE.MeshStandardMaterial({ color: "#06121e", roughness: 0.2, metalness: 0.3 }),
    }),
    []
  );
  mats.racha.opacity = clamp(racha * 3) * brilho;
  void t;
  return (
    <group position={LAGO.c}>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.03, 0]} material={mats.gelo} receiveShadow>
        <circleGeometry args={[LAGO.r, 64]} />
      </mesh>
      {racha > 0 && (
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.05, 0]} scale={[1, 0.3 + racha * 0.7, 1]} material={mats.racha}>
          <planeGeometry args={[LAGO.r * 2, LAGO.r * 2]} />
        </mesh>
      )}
      {buraco > 0 && (
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.06, 0]} material={mats.agua}>
          <circleGeometry args={[buraco * 9, 32]} />
        </mesh>
      )}
    </group>
  );
};
export const Vila: React.FC<{ t: number; janela?: number; tochas?: number; gelo?: (x: number, z: number) => number; semTotem?: boolean }> = ({ t, janela = 1.2, tochas = 1, gelo, semTotem }) => (
  <group>
    {CASAS.map((c, i) => (
      <CasaM key={i} c={c} janela={gelo ? janela * (1 - gelo(c.x, c.z) * 0.7) : janela} gelo={gelo ? gelo(c.x, c.z) : 0} />
    ))}
    {TOCHAS.map((p, i) => (
      <group key={i} position={p}>
        <Tocha t={t + i} luz={i < 4 ? tochas : 0} />
      </group>
    ))}
    <Bandeirinhas a={[-6, 1.95, 4]} b={[6, 1.95, 4]} />
    <Bandeirinhas a={[-9, 1.95, -4]} b={[-3, 1.95, 9]} />
    <Bandeirinhas a={[9, 1.95, -4]} b={[3, 1.95, 9]} />
    {/* totem da praça */}
    <group position={[0, 0, 2]} visible={!semTotem}>
      <mesh position={[0, 1.6, 0]} material={M("#7a5a3a", 0.9)} castShadow>
        <cylinderGeometry args={[0.28, 0.34, 3.2, 8]} />
      </mesh>
      <mesh position={[0, 3.4, 0]} material={M("#f2c12e", 0.6)} castShadow>
        <octahedronGeometry args={[0.45, 0]} />
      </mesh>
    </group>
    {/* barris e trenó */}
    {[
      [-4, 0, 7],
      [5, 0, -6],
    ].map((p, i) => (
      <mesh key={i} position={[p[0], 0.4, p[2]]} material={M("#6a4428", 0.9)} castShadow>
        <cylinderGeometry args={[0.32, 0.35, 0.8, 10]} />
      </mesh>
    ))}
  </group>
);

// ---------------- Montanha dos Ovos (ninho de cristal) ----------------
export const NINHO: V3 = [0, 0, 0];
let _crist: THREE.BufferGeometry | null = null;
function geoCristais() {
  if (_crist) return _crist;
  const r = rng(91);
  const parts: THREE.BufferGeometry[] = [];
  for (let i = 0; i < 46; i++) {
    const a = (i / 46) * Math.PI * 2 + r() * 0.1;
    const R = 8.5 + r() * 2.5;
    const hgt = 1.5 + r() * 4.5;
    const g = new THREE.CylinderGeometry(0.01, 0.3 + r() * 0.35, hgt, 6);
    g.rotateZ((r() - 0.5) * 0.5);
    g.rotateX((r() - 0.5) * 0.5 - 0.2);
    g.translate(Math.cos(a) * R, hgt / 2 - 0.2, Math.sin(a) * R);
    parts.push(g.toNonIndexed());
  }
  parts.forEach((p) => p.deleteAttribute("uv"));
  _crist = mergeGeometries(parts)!;
  _crist.computeVertexNormals();
  return _crist;
}
export const OVOS_NINHO: { p: V3; cor: string }[] = (() => {
  const r = rng(95);
  const cores = ["#7fe8ff", "#ff9ae0", "#ffe27a", "#9affb0", "#b89aff"];
  const out: { p: V3; cor: string }[] = [];
  // longe dos lugares das crianças, dos ovos principais e do caminho do Kai
  const livres: [number, number][] = [
    [0, 3.6], [-3.3, 1.5], [3.2, 1.3], [1.0, -2.0], [1.0, -1.15], [-2.5, 1.9], [2.4, 1.8], [-1.0, -1.0], [-1.0, 0.1], [0, 2.0], [-0.5, 0.8], [0.8, 0.8], [1.0, -2.8],
  ];
  let tent = 0;
  while (out.length < 24 && tent++ < 500) {
    const a = r() * Math.PI * 2;
    const R = 3.2 + r() * 4.2;
    const x = Math.cos(a) * R,
      z = Math.sin(a) * R;
    if (livres.some(([lx, lz]) => Math.hypot(lx - x, lz - z) < 1.5)) continue;
    if (out.some((o) => Math.hypot(o.p[0] - x, o.p[2] - z) < 0.7)) continue;
    out.push({ p: [x, 0, z], cor: cores[out.length % 5] });
  }
  return out;
})();
export const Ninho: React.FC<{ t: number; runas?: number; semOvos?: boolean }> = ({ t, runas = 1, semOvos }) => {
  const cristal = useMemo(() => new THREE.MeshStandardMaterial({ color: "#9fe6ff", roughness: 0.05, metalness: 0.1, emissive: new THREE.Color("#3fb8ff"), emissiveIntensity: 0.3, transparent: true, opacity: 0.9 }), []);
  return (
    <group position={NINHO}>
      {/* platô de pedra com neve */}
      <mesh position={[0, -0.4, 0]} material={M("#7a8496", 0.9)} receiveShadow castShadow>
        <cylinderGeometry args={[12, 14, 0.8, 24]} />
      </mesh>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.01, 0]} material={neveMat()} receiveShadow>
        <circleGeometry args={[12, 48]} />
      </mesh>
      <mesh geometry={geoCristais()} material={cristal} castShadow />
      <Runas p={[0, 0.03, 0]} raio={6} giro={t * 0.15} forca={runas} />
      {!semOvos &&
        OVOS_NINHO.map((o, i) => {
          const OvoMini = () => (
            <mesh scale={[0.2, 0.26, 0.2]} position={[0, 0.25, 0]} castShadow>
              <sphereGeometry args={[1, 14, 10]} />
              <meshStandardMaterial color={o.cor} roughness={0.08} emissive={o.cor} emissiveIntensity={0.35} />
            </mesh>
          );
          return (
            <group key={i} position={o.p}>
              <OvoMini />
            </group>
          );
        })}
    </group>
  );
};
