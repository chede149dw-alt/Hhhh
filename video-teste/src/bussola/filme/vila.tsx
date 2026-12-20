// Peças extras da vila para o filme: parede de névoa, torre do Guardião no morro, portão, cano e luzes na névoa.
import * as THREE from "three";
import React, { useMemo } from "react";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { stoneBlockTex, plankTex, roofTex, dirtTex } from "../lib/tex";
import { Pal, Preset } from "../lib/presets";
import { Fumaca } from "../lib/fumaca";
import { rng, V3 } from "../lib/util";

const MARGEM_Y = 0.6;
export const R_NEVOA = 95;
export const TORRE = new THREE.Vector3(-52, MARGEM_Y, -58);
export const TORRE_BASE_Y = 10.2;
export const TORRE_ALT = 13;
export const TORRE_R = 2.4;
// direção da torre para a vila (a janela principal olha para cá)
export const TORRE_FRENTE = new THREE.Vector3(-TORRE.x, 0, -TORRE.z).normalize();
export const TORRE_ANG = Math.atan2(TORRE_FRENTE.x, TORRE_FRENTE.z); // rotY que aponta +z para a vila
export const JANELA_Y = TORRE_BASE_Y + 9.2;
export const JANELA_POS = TORRE.clone().setY(JANELA_Y).addScaledVector(TORRE_FRENTE, TORRE_R + 0.55);
export const CHAMINE_TOPO = TORRE.clone().setY(TORRE_BASE_Y + TORRE_ALT + 5.6).addScaledVector(TORRE_FRENTE, -1.1);
export const PORTAO = new THREE.Vector3(89, MARGEM_Y, 0);

export type ExtrasProps = {
  nevoa?: number; // 0..1 parede de névoa
  nevoaAvanca?: number; // 0..1 névoa engrossando para dentro da vila
  luzes?: number; // 0..1 luzinhas dentro da névoa
  janela?: number; // brilho da janela da torre
  cano?: boolean;
  fumacaChamine?: number;
  torreCinza?: number; // 0..1 a torre enchendo de névoa por dentro
  estouro?: number; // segundos desde que as janelas estouraram (<0 = ainda não)
  portaoAberto?: number;
};

// ---------- ruído para a parede ----------
const noiseGLSL = `
float hash(vec3 p){ p = fract(p*0.3183099 + 0.1); p *= 17.0; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
float vnoise(vec3 x){ vec3 i = floor(x); vec3 f = fract(x); f = f*f*(3.0-2.0*f);
 return mix(mix(mix(hash(i+vec3(0,0,0)),hash(i+vec3(1,0,0)),f.x), mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x),f.y),
            mix(mix(hash(i+vec3(0,0,1)),hash(i+vec3(1,0,1)),f.x), mix(hash(i+vec3(0,1,1)),hash(i+vec3(1,1,1)),f.x),f.y), f.z); }
float fbm(vec3 p){ float a = 0.5, s = 0.0; for (int i=0;i<5;i++){ s += a*vnoise(p); p = p*2.03 + 7.1; a *= 0.5; } return s; }
`;

function paredeMat(seed: number) {
  return new THREE.ShaderMaterial({
    transparent: true,
    depthWrite: false,
    side: THREE.BackSide,
    fog: true,
    uniforms: THREE.UniformsUtils.merge([THREE.UniformsLib.fog, { t: { value: 0 }, dens: { value: 1 }, cor: { value: new THREE.Color() }, seed: { value: seed }, alto: { value: 50 } }]),
    vertexShader: `varying vec3 vW;
#include <fog_pars_vertex>
void main(){ vec4 w = modelMatrix*vec4(position,1.0); vW = w.xyz; vec4 mvPosition = viewMatrix*w; gl_Position = projectionMatrix*mvPosition;
#include <fog_vertex>
}`,
    fragmentShader: `uniform float t; uniform float dens; uniform vec3 cor; uniform float seed; uniform float alto; varying vec3 vW;
#include <fog_pars_fragment>
${noiseGLSL}
void main(){
  vec3 p = vW*vec3(0.035,0.06,0.035) + vec3(seed*3.7 + t*0.04, -t*0.05, seed*1.3 - t*0.03);
  float n = fbm(p);
  float n2 = fbm(p*2.3 + 11.0 + t*0.05);
  float bill = smoothstep(0.3, 0.85, n*0.7 + n2*0.45);
  float ang = atan(vW.z, vW.x);
  float topo = alto*(0.55 + 0.7*fbm(vec3(ang*7.0 + seed, t*0.03, seed*2.1)));
  float a = dens * (0.72 + 0.45*bill);
  a *= 1.0 - smoothstep(topo*0.72, topo, vW.y);
  a *= smoothstep(-0.5, 1.5, vW.y);
  float luz = smoothstep(0.0, topo, vW.y);
  vec3 c = cor * (0.6 + 0.55*bill) * (0.78 + 0.42*luz);
  gl_FragColor = vec4(c, clamp(a, 0.0, 1.0));
  #include <colorspace_fragment>
  #include <fog_fragment>
}`,
  });
}

const ParedeNevoa: React.FC<{ t: number; dens: number; avanca: number; pal: Pal }> = ({ t, dens, avanca, pal }) => {
  const camadas = useMemo(
    () =>
      [
        { r: 92, s: 1 },
        { r: 97, s: 2 },
        { r: 103, s: 3 },
        { r: 112, s: 4 },
      ].map((c) => ({ ...c, mat: paredeMat(c.s) })),
    []
  );
  // camada que avança para dentro da vila quando a névoa engrossa
  const inner = useMemo(() => paredeMat(9), []);
  camadas.forEach((c) => {
    c.mat.uniforms.t.value = t;
    c.mat.uniforms.dens.value = dens * (c.r > 100 ? 1 : 0.85);
    c.mat.uniforms.cor.value.set(pal.parede);
    c.mat.uniforms.alto.value = 26 + c.s * 4;
  });
  const rIn = THREE.MathUtils.lerp(91, 62, avanca);
  inner.uniforms.t.value = t;
  inner.uniforms.dens.value = avanca * 0.8;
  inner.uniforms.alto.value = THREE.MathUtils.lerp(12, 26, avanca);
  inner.uniforms.cor.value.set(pal.parede);
  return (
    <group>
      {camadas.map((c, i) => (
        <mesh key={i} material={c.mat} position={[0, MARGEM_Y + 25, 0]} renderOrder={2 + i}>
          <cylinderGeometry args={[c.r, c.r, 50, 96, 1, true]} />
        </mesh>
      ))}
      {avanca > 0.001 && (
        <mesh material={inner} position={[0, MARGEM_Y + 13, 0]} renderOrder={1}>
          <cylinderGeometry args={[rIn, rIn, 26, 96, 1, true]} />
        </mesh>
      )}
    </group>
  );
};

// luzinhas piscando dentro da névoa
let _spr: THREE.Texture | null = null;
function spr() {
  if (_spr) return _spr;
  const c = document.createElement("canvas");
  c.width = c.height = 64;
  const ctx = c.getContext("2d")!;
  const g = ctx.createRadialGradient(32, 32, 0, 32, 32, 32);
  g.addColorStop(0, "rgba(255,255,255,1)");
  g.addColorStop(0.2, "rgba(255,255,255,0.7)");
  g.addColorStop(1, "rgba(255,255,255,0)");
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, 64, 64);
  _spr = new THREE.CanvasTexture(c);
  return _spr;
}
const LuzesNevoa: React.FC<{ t: number; k: number }> = ({ t, k }) => {
  const N = 90;
  const { geo, base } = useMemo(() => {
    const r = rng(77);
    const base = Array.from({ length: N }, () => ({ a: r() * Math.PI * 2, d: 93 + r() * 8, y: 1.2 + r() * 3.5, ph: r() * 6.28, f: 0.6 + r() * 1.6 }));
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.BufferAttribute(new Float32Array(N * 3), 3));
    geo.setAttribute("color", new THREE.BufferAttribute(new Float32Array(N * 3), 3));
    return { geo, base };
  }, []);
  const mat = useMemo(
    () => new THREE.PointsMaterial({ size: 2.6, map: spr(), vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }),
    []
  );
  const P = geo.getAttribute("position") as THREE.BufferAttribute;
  const C = geo.getAttribute("color") as THREE.BufferAttribute;
  base.forEach((b, i) => {
    const on = i / N < k ? 1 : 0;
    const bl = on * (0.25 + 0.75 * Math.pow(0.5 + 0.5 * Math.sin(t * b.f + b.ph), 2));
    const a = b.a + Math.sin(t * 0.1 + b.ph) * 0.01;
    P.setXYZ(i, Math.cos(a) * b.d, MARGEM_Y + b.y + Math.sin(t * 0.7 + b.ph) * 0.3, Math.sin(a) * b.d);
    C.setXYZ(i, 0.75 * bl, 0.95 * bl, 1.0 * bl);
  });
  P.needsUpdate = C.needsUpdate = true;
  return <points geometry={geo} material={mat} frustumCulled={false} renderOrder={20} />;
};

// ---------- torre do Guardião ----------
const pedra = () => new THREE.MeshStandardMaterial({ map: stoneBlockTex([4, 4]), color: "#b8b0a8", roughness: 0.92 });
export const Torre: React.FC<{ janela: number; cinza: number; estouro: number; t: number; fumaca: number; pal: Pal }> = ({ janela, cinza, estouro, t, fumaca, pal }) => {
  const m = useMemo(() => {
    const ard = roofTex("ardosia", 215, 14, 30);
    ard.wrapS = ard.wrapT = THREE.RepeatWrapping;
    ard.repeat.set(3, 2);
    return {
      pedra: pedra(),
      morro: new THREE.MeshStandardMaterial({ color: "#7c9150", roughness: 1 }),
      telhado: new THREE.MeshStandardMaterial({ map: ard, roughness: 0.8 }),
      madeira: new THREE.MeshStandardMaterial({ map: plankTex([1, 2], 28), roughness: 0.85 }),
      vidro: new THREE.MeshStandardMaterial({ color: "#ffcf80", emissive: new THREE.Color("#ffb24a"), emissiveIntensity: 2, roughness: 0.3 }),
      escuro: new THREE.MeshStandardMaterial({ color: "#1b1a22", roughness: 1 }),
      cinza: new THREE.MeshStandardMaterial({ color: "#9a9ca4", emissive: new THREE.Color("#5c5f68"), emissiveIntensity: 0.3, roughness: 1 }),
      caminho: new THREE.MeshStandardMaterial({ map: dirtTex([2, 10]), roughness: 1 }),
    };
  }, []);
  // janela principal: acesa (quente) ou cheia de névoa (cinza)
  m.vidro.emissiveIntensity = janela * 2.4;
  m.vidro.color.set(janela > 0.05 ? "#ffcf80" : "#2a2a33");
  if (cinza > 0) {
    m.vidro.color.lerp(new THREE.Color("#a8abb3"), cinza);
    m.vidro.emissive.set("#ffb24a").lerp(new THREE.Color("#6e7078"), cinza);
    m.vidro.emissiveIntensity = Math.max(m.vidro.emissiveIntensity, cinza * 0.8);
  }
  const janelas: { y: number; a: number }[] = [
    { y: 9.2, a: 0 },
    { y: 5.5, a: 1.9 },
    { y: 6.8, a: -2.1 },
    { y: 3.2, a: 0.6 },
  ];
  const base = TORRE_BASE_Y;
  return (
    <group>
      {/* morro */}
      <mesh position={[TORRE.x, MARGEM_Y - 2, TORRE.z]} scale={[20, 12.4, 20]} material={m.morro} receiveShadow castShadow>
        <sphereGeometry args={[1, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2]} />
      </mesh>
      <group position={[TORRE.x, 0, TORRE.z]} rotation={[0, TORRE_ANG, 0]}>
        <mesh position={[0, base + TORRE_ALT / 2, 0]} material={m.pedra} castShadow receiveShadow>
          <cylinderGeometry args={[TORRE_R, TORRE_R * 1.12, TORRE_ALT, 20]} />
        </mesh>
        {/* beiral */}
        <mesh position={[0, base + TORRE_ALT + 0.15, 0]} material={m.pedra} castShadow>
          <cylinderGeometry args={[TORRE_R + 0.35, TORRE_R + 0.35, 0.5, 20]} />
        </mesh>
        <mesh position={[0, base + TORRE_ALT + 2.9, 0]} material={m.telhado} castShadow>
          <coneGeometry args={[TORRE_R + 0.9, 5.4, 20]} />
        </mesh>
        {/* chaminé atrás */}
        <mesh position={[0, base + TORRE_ALT + 3.2, -1.1]} material={m.pedra} castShadow>
          <boxGeometry args={[0.9, 4.8, 0.9]} />
        </mesh>
        {/* porta */}
        <mesh position={[0, base + 1.1, TORRE_R * 1.1 + 0.02]} material={m.madeira}>
          <boxGeometry args={[1.2, 2.2, 0.12]} />
        </mesh>
        {/* janelas em sacada (caixas que saem da parede) */}
        {janelas.map((j, i) => (
          <group key={i} rotation={[0, j.a, 0]}>
            <group position={[0, base + j.y, TORRE_R + 0.05]}>
              {/* moldura */}
              <mesh position={[0, 0, 0.3]} material={m.pedra} castShadow>
                <boxGeometry args={[1.7, 2.3, 0.7]} />
              </mesh>
              <mesh position={[0, 0, 0.66]} material={i === 0 ? m.vidro : cinza > 0.3 ? m.cinza : m.escuro}>
                <planeGeometry args={[1.15, 1.7]} />
              </mesh>
              {/* cruz da janela */}
              <mesh position={[0, 0, 0.68]} material={m.madeira}>
                <boxGeometry args={[0.08, 1.7, 0.04]} />
              </mesh>
              <mesh position={[0, 0.1, 0.68]} material={m.madeira}>
                <boxGeometry args={[1.15, 0.08, 0.04]} />
              </mesh>
            </group>
          </group>
        ))}
        {janela > 0.05 && <pointLight position={[0, base + 9.2, TORRE_R + 1.6]} color="#ffb060" intensity={janela * 60} distance={18} decay={2} />}
        {/* caminho morro abaixo */}
        <mesh position={[0, MARGEM_Y + 4.8, TORRE_R + 9]} rotation={[-Math.PI / 2 + 0.55, 0, 0]} material={m.caminho} receiveShadow>
          <planeGeometry args={[2, 20]} />
        </mesh>
      </group>
      {/* fumaça cinza saindo da chaminé e descendo sobre a vila */}
      {fumaca > 0 && (
        <Fumaca
          t={t}
          n={70}
          seed={41}
          intensidade={fumaca}
          cor={pal.parede}
          opacidade={0.9}
          tamanho={[2, 11]}
          modo={{ tipo: "jato", origem: CHAMINE_TOPO, dir: new THREE.Vector3(0, 1, 0), vel: 2.2, abre: 5, vida: 9, vento: TORRE_FRENTE.clone().multiplyScalar(0.6).add(new THREE.Vector3(0, -0.1, 0)) }}
        />
      )}
      {/* janelas estourando de névoa */}
      {estouro >= 0 &&
        janelas.map((j, i) => {
          const dir = new THREE.Vector3(Math.sin(TORRE_ANG + j.a), 0, Math.cos(TORRE_ANG + j.a));
          const o = TORRE.clone().setY(base + j.y).addScaledVector(dir, TORRE_R + 0.8);
          return (
            <Fumaca
              key={i}
              t={estouro + i * 0.13}
              n={40}
              seed={50 + i}
              cor="#b0b2ba"
              opacidade={1}
              tamanho={[1, 6]}
              intensidade={Math.min(1, estouro * 3)}
              modo={{ tipo: "jato", origem: o, dir: dir.add(new THREE.Vector3(0, 0.25, 0)), vel: 4.5, abre: 2.5, vida: 2.2, sobe: 0.4 }}
            />
          );
        })}
    </group>
  );
};

// ---------- cano do fole até a chaminé ----------
const Cano: React.FC = () => {
  const { geo, aneis } = useMemo(() => {
    const ang = Math.atan2(TORRE.z, TORRE.x);
    const P = (d: number, y: number, lat = 0) => new THREE.Vector3(Math.cos(ang) * d - Math.sin(ang) * lat, y, Math.sin(ang) * d + Math.cos(ang) * lat);
    const ch = CHAMINE_TOPO.clone();
    const curve = new THREE.CatmullRomCurve3([
      P(130, MARGEM_Y + 0.6, 3),
      P(108, MARGEM_Y + 0.8, 2),
      P(95, MARGEM_Y + 2, 1),
      P(86, MARGEM_Y + 6, 0.5),
      P(80, MARGEM_Y + 11, 0),
      ch.clone().add(new THREE.Vector3(0, 0, 0)).addScaledVector(TORRE_FRENTE, -4).setY(ch.y - 1.5),
      ch.clone().addScaledVector(TORRE_FRENTE, -1.2).setY(ch.y - 0.6),
    ]);
    const geo = new THREE.TubeGeometry(curve, 160, 0.55, 14, false);
    const aneis: THREE.BufferGeometry[] = [];
    for (let k = 0.02; k < 0.97; k += 0.035) {
      const p = curve.getPointAt(k);
      const tg = curve.getTangentAt(k);
      const r = new THREE.TorusGeometry(0.62, 0.09, 6, 16);
      r.lookAt(tg);
      r.translate(p.x, p.y, p.z);
      aneis.push(r);
    }
    return { geo, aneis: mergeGeometries(aneis)! };
  }, []);
  return (
    <group>
      <mesh geometry={geo} castShadow receiveShadow>
        <meshStandardMaterial color="#4b4641" metalness={0.6} roughness={0.5} />
      </mesh>
      <mesh geometry={aneis} castShadow>
        <meshStandardMaterial color="#2c2826" metalness={0.7} roughness={0.4} />
      </mesh>
    </group>
  );
};

// ---------- portão na beira da névoa ----------
export const Portao: React.FC<{ aberto: number; lanterna?: number }> = ({ aberto, lanterna = 0 }) => {
  const m = useMemo(
    () => ({
      madeira: new THREE.MeshStandardMaterial({ map: plankTex([1, 3], 26), roughness: 0.85 }),
      poste: new THREE.MeshStandardMaterial({ color: "#4a3220", roughness: 0.9 }),
      pedra: pedra(),
      terra: new THREE.MeshStandardMaterial({ map: dirtTex([2, 12]), roughness: 1 }),
      ferro: new THREE.MeshStandardMaterial({ color: "#2a2624", metalness: 0.6, roughness: 0.5 }),
      vidro: new THREE.MeshBasicMaterial({ color: new THREE.Color(3.2, 1.9, 0.8), toneMapped: false }),
    }),
    []
  );
  const folha = (s: number) => (
    <group position={[0, 0, s * 1.6]} rotation={[0, -s * (0.25 + aberto * 1.1), 0]}>
      <mesh position={[0, 1.5, -s * 0.8]} material={m.madeira} castShadow receiveShadow>
        <boxGeometry args={[0.14, 2.6, 1.6]} />
      </mesh>
      <mesh position={[0.09, 1.5, -s * 0.8]} rotation={[s * 0.95, 0, 0]} material={m.poste}>
        <boxGeometry args={[0.06, 0.14, 1.95]} />
      </mesh>
      {[0.6, 2.4].map((y) => (
        <mesh key={y} position={[0.09, y, -s * 0.8]} material={m.ferro}>
          <boxGeometry args={[0.04, 0.12, 1.5]} />
        </mesh>
      ))}
    </group>
  );
  return (
    <group position={PORTAO.toArray()}>
      {[-1, 1].map((s) => (
        <group key={s}>
          <mesh position={[0, 1.9, s * 1.75]} material={m.poste} castShadow>
            <boxGeometry args={[0.45, 3.8, 0.45]} />
          </mesh>
          {/* muretas de pedra dos lados */}
          <mesh position={[0, 0.7, s * 6]} material={m.pedra} castShadow receiveShadow>
            <boxGeometry args={[0.8, 1.4, 8]} />
          </mesh>
        </group>
      ))}
      <mesh position={[0, 3.75, 0]} material={m.poste} castShadow>
        <boxGeometry args={[0.5, 0.4, 4.6]} />
      </mesh>
      {/* placa */}
      <mesh position={[-0.28, 3.25, 0]} material={m.madeira}>
        <boxGeometry args={[0.08, 0.55, 1.6]} />
      </mesh>
      {folha(-1)}
      {folha(1)}
      {/* lanternas nos postes (de noite) */}
      {lanterna > 0 &&
        [-1, 1].map((s) => (
          <group key={`l${s}`} position={[-0.42, 2.75, s * 1.75]}>
            <mesh material={m.ferro} position={[0.12, 0.32, 0]}>
              <boxGeometry args={[0.3, 0.05, 0.05]} />
            </mesh>
            <mesh material={m.ferro} position={[0, 0.17, 0]}>
              <boxGeometry args={[0.26, 0.06, 0.26]} />
            </mesh>
            <mesh material={m.vidro}>
              <boxGeometry args={[0.18, 0.26, 0.18]} />
            </mesh>
            <pointLight color="#ffa04a" intensity={lanterna * 6} distance={9} decay={1.6} />
          </group>
        ))}
      {/* trilha de terra até o portão (vem da vila, -x) */}
      <mesh position={[-14, 0.03, 0]} rotation={[-Math.PI / 2, 0, 0]} material={m.terra} receiveShadow>
        <planeGeometry args={[34, 3]} />
      </mesh>
    </group>
  );
};

export const Extras: React.FC<ExtrasProps & { frame: number; pal: Pal; preset: Preset }> = ({
  frame,
  pal,
  nevoa = 1,
  nevoaAvanca = 0,
  luzes = 0,
  janela = 0,
  cano = false,
  fumacaChamine = 0,
  torreCinza = 0,
  estouro = -1,
  portaoAberto = 0,
  preset,
}) => {
  const t = frame / 30;
  return (
    <>
      <Torre janela={janela} cinza={torreCinza} estouro={estouro} t={t} fumaca={fumacaChamine} pal={pal} />
      <Portao aberto={portaoAberto} lanterna={preset === "noite" ? 1 : 0} />
      {cano && <Cano />}
      {nevoa > 0.001 && <ParedeNevoa t={t} dens={nevoa} avanca={nevoaAvanca} pal={pal} />}
      {luzes > 0 && <LuzesNevoa t={t} k={luzes} />}
    </>
  );
};

export const _v: V3 = [0, 0, 0];
