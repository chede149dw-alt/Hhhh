// Boneco do filme 2: o mesmo boneco em blocos do filme 1, com dois recursos novos
//  - "cinza": material desbotado (Apagado), com uma linha de cor que sobe dos pés à cabeça;
//  - "silhueta": o boneco inteiro chapado de preto (as sombras vivas na parede e no chão).
import * as THREE from "three";
import React, { useMemo } from "react";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { ESCALA, Pose, Spec } from "../bussola/Boneco";
import { faceTex, Expr } from "../bussola/lib/rosto";

export { ESCALA };
export type { Pose, Spec, Expr };

const geoCache = new Map<string, THREE.BufferGeometry>();
const rbox = (w: number, h: number, d: number, r = 0.08) => {
  const k = `${w},${h},${d},${r}`;
  if (!geoCache.has(k)) geoCache.set(k, new RoundedBoxGeometry(w, h, d, 3, r));
  return geoCache.get(k)!;
};

// ---------- desbotado (Apagado) ----------
export type CinzaU = { cinza: { value: number }; limite: { value: number } };
const uniformes = new Map<string, CinzaU>();
export function cinzaU(chave: string): CinzaU {
  if (!uniformes.has(chave)) uniformes.set(chave, { cinza: { value: 0 }, limite: { value: -999 } });
  return uniformes.get(chave)!;
}
const patchCache = new Map<string, THREE.Material>();
let _id = 0;
const ids = new WeakMap<THREE.Material, number>();
// clona o material e injeta: cor -> cinza claro onde y(mundo) > limite
export function desbotar(m: THREE.Material, chave: string): THREE.Material {
  if (!ids.has(m)) ids.set(m, ++_id);
  const k = `${ids.get(m)}|${chave}`;
  const c = patchCache.get(k);
  if (c) return c;
  const u = cinzaU(chave);
  const n = m.clone();
  n.onBeforeCompile = (sh) => {
    sh.uniforms.uCinza = u.cinza;
    sh.uniforms.uLimite = u.limite;
    sh.vertexShader = sh.vertexShader
      .replace("#include <common>", "#include <common>\nvarying float vWY;")
      .replace("#include <worldpos_vertex>", "#include <worldpos_vertex>\nvWY = (modelMatrix * vec4(transformed, 1.0)).y;");
    sh.fragmentShader = sh.fragmentShader
      .replace("#include <common>", "#include <common>\nvarying float vWY; uniform float uCinza; uniform float uLimite;")
      .replace(
        "#include <color_fragment>",
        `#include <color_fragment>
        { float l = dot(diffuseColor.rgb, vec3(0.3, 0.55, 0.15));
          float borda = smoothstep(uLimite - 0.04, uLimite + 0.04, vWY);
          float k = uCinza * borda;
          diffuseColor.rgb = mix(diffuseColor.rgb, vec3(l * 0.55 + 0.28) * vec3(0.93, 0.95, 1.0), k); }`
      );
  };
  n.customProgramCacheKey = () => `cinza-${chave}`;
  patchCache.set(k, n);
  return n;
}

// silhueta: preto azulado chapado (com leve transparência)
// estêncil: cada pixel de sombra é pintado uma vez só (braço sobre o corpo não escurece de novo)
const comEstencil = (m: THREE.Material) => {
  m.stencilWrite = true;
  m.stencilRef = 1;
  m.stencilFunc = THREE.NotEqualStencilFunc;
  m.stencilZPass = THREE.ReplaceStencilOp;
  m.stencilFail = THREE.KeepStencilOp;
  m.stencilZFail = THREE.KeepStencilOp;
  return m;
};
export const SIL = comEstencil(new THREE.MeshBasicMaterial({ color: "#07070d", transparent: true, opacity: 0.86, depthWrite: false, side: THREE.DoubleSide, fog: false }));
export const silMat = (op: number) => {
  const k = Math.round(op * 20);
  if (!silCache.has(k)) silCache.set(k, comEstencil(new THREE.MeshBasicMaterial({ color: "#07070d", transparent: true, opacity: (k / 20) * 0.88, depthWrite: false, side: THREE.DoubleSide, fog: false })) as THREE.MeshBasicMaterial);
  return silCache.get(k)!;
};
const silCache = new Map<number, THREE.MeshBasicMaterial>();

export type BonecoProps = {
  spec: Spec;
  expr: Expr;
  pose?: Pose;
  position?: [number, number, number];
  rotY?: number;
  largura?: number;
  naMao?: React.ReactNode;
  naMaoE?: React.ReactNode;
  escala?: number;
  cinza?: string; // chave dos uniformes de desbotado (ver cinzaU)
  silhueta?: THREE.Material; // tudo com este material (sombra viva)
  cabeloNo?: React.ReactNode; // substitui o cabelo do spec (ex.: chapéu voando)
  bochecha?: number; // 0..1 bochechas infladas (prendendo o ar); acima de 0.6 vão ficando vermelhas
  sombra?: boolean;
};

export const Boneco2: React.FC<BonecoProps> = ({ spec, expr, pose = {}, position = [0, 0, 0], rotY = 0, largura = 1, naMao, naMaoE, escala = 1, cinza, silhueta, cabeloNo, sombra = true, bochecha = 0 }) => {
  const bochMat = useMemo(() => new THREE.MeshStandardMaterial({ color: spec.pele, roughness: 0.55 }), [spec.pele]);
  bochMat.color.set(spec.pele).lerp(new THREE.Color("#ff5a5a"), Math.max(0, bochecha - 0.55) * 1.4);
  const skinMat = useMemo(() => new THREE.MeshStandardMaterial({ color: spec.pele, roughness: 0.6 }), [spec.pele]);
  skinMat.color.set(spec.pele).lerp(new THREE.Color("#e8484a"), Math.max(0, bochecha - 0.6) * 0.9);
  const faceMat = useMemo(() => new THREE.MeshStandardMaterial({ transparent: true, roughness: 0.6, polygonOffset: true, polygonOffsetFactor: -2 }), []);
  faceMat.map = faceTex(expr);
  faceMat.needsUpdate = true;
  const M = (m: THREE.Material | THREE.Material[]): THREE.Material | THREE.Material[] => {
    if (silhueta) return silhueta;
    if (!cinza) return m;
    return Array.isArray(m) ? m.map((x) => desbotar(x, cinza)) : desbotar(m, cinza);
  };
  const skin = M(skinMat) as THREE.Material;
  const face = silhueta ? null : (M(faceMat) as THREE.Material);
  const p = pose;
  const pivotY = 2.6;
  const cs = sombra && !silhueta;
  // cabelo: troca o material de todos os meshes do nó (silhueta / cinza) clonando a árvore
  const cabelo = cabeloNo ?? spec.cabelo?.(spec.pele);
  const cabeloFinal = silhueta || cinza ? <TrocaMat no={cabelo} f={(m) => M(m) as THREE.Material} sombra={cs} /> : cabelo;
  return (
    <group position={position} rotation={[0, rotY, 0]}>
      <group scale={ESCALA * escala}>
        <group position={[0, pivotY, 0]} rotation={[p.pitch ?? 0, 0, 0]}>
          <group position={[0, -pivotY, 0]}>
            {[-1, 1].map((s) => (
              <group key={s} position={[s * 0.5 * largura, 2, 0]} rotation={[s < 0 ? p.pernaE ?? 0 : p.pernaD ?? 0, 0, 0]}>
                <mesh position={[0, -1, 0]} geometry={rbox(0.98 * largura, 2, 1, 0.05)} material={M(spec.perna)} castShadow={cs} receiveShadow={!silhueta} />
              </group>
            ))}
            <group position={[0, 2, 0]} rotation={[p.tronco ?? 0, 0, 0]}>
              <mesh position={[0, 1, 0]} geometry={rbox(2 * largura, 2, 1, 0.05)} material={M(spec.tronco)} castShadow={cs} receiveShadow={!silhueta} />
              {spec.acessorioTronco && (silhueta || cinza ? <TrocaMat no={spec.acessorioTronco} f={(m) => M(m) as THREE.Material} sombra={cs} /> : spec.acessorioTronco)}
              {[-1, 1].map((s) => (
                <group key={s} position={[s * (1 * largura + 0.5), 1.9, 0]} rotation={[s < 0 ? p.bracoE ?? 0 : p.bracoD ?? 0, 0, s < 0 ? -(p.bracoEz ?? 0) : p.bracoDz ?? 0]}>
                  <mesh position={[0, -0.9, 0]} geometry={rbox(0.98, 2, 0.98, 0.05)} material={M(spec.braco)} castShadow={cs} receiveShadow={!silhueta} />
                  {s > 0 && naMao && <group position={[0, -1.95, 0]}>{silhueta ? <TrocaMat no={naMao} f={() => silhueta} sombra={false} /> : naMao}</group>}
                  {s < 0 && naMaoE && <group position={[0, -1.95, 0]}>{silhueta ? <TrocaMat no={naMaoE} f={() => silhueta} sombra={false} /> : naMaoE}</group>}
                </group>
              ))}
              <group position={[0, 2.0, 0]} rotation={[p.cabecaX ?? 0, p.cabecaY ?? 0, p.cabecaZ ?? 0]}>
                <mesh position={[0, 0.66, 0]} geometry={rbox(1.25, 1.2, 1.25, 0.11)} material={skin} castShadow={cs} receiveShadow={!silhueta} />
                {face && (
                  <mesh position={[0, 0.66, 0.628]} material={face}>
                    <planeGeometry args={[1.16, 1.12]} />
                  </mesh>
                )}
                <group position={[0, 0.66, 0]}>{cabeloFinal}</group>
                {bochecha > 0.02 &&
                  [-1, 1].map((sx) => (
                    <mesh key={`b${sx}`} position={[sx * 0.34, 0.47, 0.6]} scale={[0.27 * bochecha, 0.22 * bochecha, 0.16 * bochecha]} material={silhueta ?? (cinza ? desbotar(bochMat, cinza) : bochMat)} castShadow={false}>
                      <sphereGeometry args={[1, 14, 10]} />
                    </mesh>
                  ))}
              </group>
            </group>
          </group>
        </group>
      </group>
    </group>
  );
};

// Percorre um nó React de meshes e troca o material (para cabelos e acessórios em silhueta/cinza).
const TrocaMat: React.FC<{ no: React.ReactNode; f: (m: THREE.Material) => THREE.Material; sombra: boolean }> = ({ no, f, sombra }) => {
  const ref = React.useRef<THREE.Group>(null);
  React.useLayoutEffect(() => {
    const g = ref.current;
    if (!g) return;
    g.traverse((o) => {
      const me = o as THREE.Mesh;
      if (!me.isMesh) return;
      const orig = (me.userData.matOrig ??= me.material) as THREE.Material | THREE.Material[];
      me.material = Array.isArray(orig) ? orig.map(f) : f(orig);
      me.castShadow = sombra;
    });
  });
  return <group ref={ref}>{no}</group>;
};
