// Efeitos de giz do filme 5: letra que se escreve e se apaga, pó (nuvens e migalhas), corpo que some/volta em pó,
// marcas de giz e o vazio de dentro do quadro.
import * as THREE from "three";
import React, { useEffect, useLayoutEffect, useMemo, useRef, useState } from "react";
import { continueRender, delayRender, staticFile } from "remotion";
import { canvasTex } from "../bussola/lib/tex";
import { clamp, rng, V3 } from "../bussola/lib/util";

// ---------- fontes de lousa (precisam estar prontas antes de desenhar as texturas) ----------
let prontas = false;
export const ComFontes: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [ok, setOk] = useState(prontas);
  const [h] = useState(() => (prontas ? null : delayRender("fontes de giz")));
  useEffect(() => {
    if (h === null) return;
    const fs = [new FontFace("Giz", `url(${staticFile("fonts/CaveatBrush.woff2")})`), new FontFace("GizForma", `url(${staticFile("fonts/CabinSketch.woff2")})`)];
    Promise.all(fs.map((f) => f.load()))
      .then((l) => l.forEach((f) => (document.fonts as unknown as { add: (f: FontFace) => void }).add(f)))
      .finally(() => {
        prontas = true;
        setOk(true);
        continueRender(h);
      });
  }, [h]);
  return ok ? <>{children}</> : null;
};

// ---------- escrita ----------
type Txt = { tex: THREE.CanvasTexture; asp: number };
const txc = new Map<string, Txt>();
export function textoTex(texto: string, cor: string, fonte = "Giz", px = 220): Txt {
  const k = `${texto}|${cor}|${fonte}|${px}`;
  const hit = txc.get(k);
  if (hit) return hit;
  const m = document.createElement("canvas").getContext("2d")!;
  m.font = `${px}px ${fonte}`;
  const w = Math.ceil(m.measureText(texto).width + px * 0.5),
    h = Math.ceil(px * 1.35);
  const tex = canvasTex(`giz-${k}`, w, h, (ctx) => {
    ctx.font = `${px}px ${fonte}`;
    ctx.textBaseline = "middle";
    ctx.lineJoin = "round";
    ctx.strokeStyle = cor;
    ctx.fillStyle = cor;
    ctx.lineWidth = px * 0.03;
    ctx.globalAlpha = 0.35;
    ctx.strokeText(texto, px * 0.25 + 3, h * 0.52 + 2);
    ctx.globalAlpha = 1;
    ctx.fillText(texto, px * 0.25, h * 0.52);
    // falhas do giz
    ctx.globalCompositeOperation = "destination-out";
    const r = rng(texto.length * 17 + 3);
    for (let i = 0; i < w * 2.4; i++) {
      ctx.fillStyle = `rgba(0,0,0,${0.25 + r() * 0.6})`;
      ctx.fillRect(r() * w, r() * h, 1 + r() * 5, 1 + r() * 3);
    }
  });
  const o = { tex, asp: w / h };
  txc.set(k, o);
  return o;
}
export const Escrita: React.FC<{ texto: string; p: V3; r?: V3; alt?: number; cor?: string; u?: number; apaga?: number; brilho?: number; fonte?: string; op?: number }> = ({ texto, p, r = [0, 0, 0], alt = 0.4, cor = "#ffffff", u = 1, apaga = 0, brilho = 1.15, fonte = "Giz", op = 1 }) => {
  const t = textoTex(texto, cor, fonte);
  const mat = useMemo(() => {
    const m = new THREE.ShaderMaterial({
      transparent: true,
      depthWrite: false,
      side: THREE.DoubleSide,
      polygonOffset: true,
      polygonOffsetFactor: -3,
      uniforms: { map: { value: null }, u: { value: 1 }, e: { value: 0 }, b: { value: 1 }, op: { value: 1 } },
      vertexShader: "varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }",
      fragmentShader: `uniform sampler2D map; uniform float u,e,b,op; varying vec2 vUv;
        void main(){ vec4 c = texture2D(map, vUv);
          float on = 1.0 - smoothstep(u - 0.02, u + 0.01, vUv.x + (0.5 - vUv.y) * 0.05);
          float ap = smoothstep(e * 1.15 - 0.12, e * 1.15, vUv.x);
          vec4 s = texture2D(map, vUv + vec2(0.012, 0.03));
          float a = max(c.a * mix(0.10, 1.0, ap), s.a * 0.13 * (1.0 - ap));
          float ponta = exp(-pow((vUv.x - u) / 0.03, 2.0)) * step(0.01, u) * step(u, 0.99);
          gl_FragColor = vec4(c.rgb * b * (1.0 + ponta * 1.5), a * on * op); }`,
    });
    m.toneMapped = false;
    return m;
  }, []);
  mat.uniforms.map.value = t.tex;
  mat.uniforms.u.value = u >= 1 ? 2 : u;
  mat.uniforms.e.value = apaga;
  mat.uniforms.b.value = brilho;
  mat.uniforms.op.value = op;
  if (u <= 0) return null;
  return (
    <mesh position={p} rotation={r} material={mat} renderOrder={3}>
      <planeGeometry args={[alt * t.asp, alt]} />
    </mesh>
  );
};

// ---------- partículas de pó: nuvens macias e migalhas ----------
const vertP = `attribute float tam; attribute float alfa; attribute vec3 cor; varying float vA; varying vec3 vC; uniform float esc;
void main(){ vA = alfa; vC = cor; vec4 mv = modelViewMatrix * vec4(position, 1.0); gl_Position = projectionMatrix * mv; gl_PointSize = min(900.0, tam * esc * projectionMatrix[1][1] / max(0.05, -mv.z)); }`;
const fragP = `varying float vA; varying vec3 vC; uniform sampler2D map; uniform float duro;
void main(){ float a = duro > 0.5 ? (1.0 - smoothstep(0.35, 0.5, length(gl_PointCoord - 0.5))) : texture2D(map, gl_PointCoord).a; if (a * vA < 0.004) discard; gl_FragColor = vec4(vC, a * vA); 
#include <colorspace_fragment>
}`;
const nuvemTex = () =>
  canvasTex("po-nuvem", 128, 128, (ctx) => {
    const r = rng(8);
    for (let i = 0; i < 26; i++) {
      const x = 64 + (r() - 0.5) * 56,
        y = 64 + (r() - 0.5) * 56,
        s = 14 + r() * 24;
      const g = ctx.createRadialGradient(x, y, 0, x, y, s);
      g.addColorStop(0, "rgba(255,255,255,0.22)");
      g.addColorStop(1, "rgba(255,255,255,0)");
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, 128, 128);
    }
  });
export type Grao = { p: V3; tam: number; a: number; cor?: string };
const _c = new THREE.Color();
const corc = new Map<string, [number, number, number]>();
const corDe = (c: string): [number, number, number] => {
  if (!corc.has(c)) {
    _c.set(c);
    corc.set(c, [_c.r, _c.g, _c.b]);
  }
  return corc.get(c)!;
};
// desenha n grãos calculados por f(i) a cada quadro
export const Graos: React.FC<{ n: number; f: (i: number) => Grao; duro?: boolean; cor?: string; luz?: number; ordem?: number }> = ({ n, f, duro = false, cor = "#f2f6fa", luz = 1, ordem = 5 }) => {
  const { geo, mat } = useMemo(() => {
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.BufferAttribute(new Float32Array(n * 3), 3));
    geo.setAttribute("cor", new THREE.BufferAttribute(new Float32Array(n * 3), 3));
    geo.setAttribute("tam", new THREE.BufferAttribute(new Float32Array(n), 1));
    geo.setAttribute("alfa", new THREE.BufferAttribute(new Float32Array(n), 1));
    const mat = new THREE.ShaderMaterial({ vertexShader: vertP, fragmentShader: fragP, transparent: true, depthWrite: false, uniforms: { map: { value: nuvemTex() }, duro: { value: duro ? 1 : 0 }, esc: { value: 960 } } });
    mat.toneMapped = false;
    return { geo, mat };
  }, [n, duro]);
  const P = geo.getAttribute("position") as THREE.BufferAttribute,
    C = geo.getAttribute("cor") as THREE.BufferAttribute,
    T = geo.getAttribute("tam") as THREE.BufferAttribute,
    A = geo.getAttribute("alfa") as THREE.BufferAttribute;
  for (let i = 0; i < n; i++) {
    const g = f(i);
    P.setXYZ(i, g.p[0], g.p[1], g.p[2]);
    const c = corDe(g.cor ?? cor);
    C.setXYZ(i, c[0] * luz, c[1] * luz, c[2] * luz);
    T.setX(i, g.tam);
    A.setX(i, g.a);
  }
  P.needsUpdate = C.needsUpdate = T.needsUpdate = A.needsUpdate = true;
  return (
    <points
      geometry={geo}
      material={mat}
      frustumCulled={false}
      renderOrder={ordem}
      onBeforeRender={(gl) => {
        mat.uniforms.esc.value = gl.getDrawingBufferSize(new THREE.Vector2()).y / 2;
      }}
    />
  );
};
const semente = new Map<string, number[][]>();
export const sorteio = (n: number, seed: number) => {
  const k = `${n}|${seed}`;
  if (!semente.has(k)) {
    const r = rng(seed);
    semente.set(k, Array.from({ length: n }, () => [r(), r(), r(), r(), r(), r()]));
  }
  return semente.get(k)!;
};
// estouro de pó: nuvem + migalhas que caem (dt = segundos desde o estouro)
export const Estouro: React.FC<{ c: V3; dt: number; tam?: V3; forca?: number; n?: number; dura?: number; cores?: string[]; seed?: number; dir?: V3; op?: number; luz?: number; grao?: number }> = ({ c, dt, tam = [0.4, 0.8, 0.3], forca = 1, n = 60, dura = 1.6, cores = ["#f2f6fa"], seed = 1, dir = [0, 0, 0], op = 0.5, luz = 0.9, grao = 1 }) => {
  if (dt <= 0 || dt > dura) return null;
  const S = sorteio(n, seed);
  const u = dt / dura;
  const freio = 1 - Math.exp(-dt * 3.2);
  const pos = (q: number[], v: number, g: number): V3 => {
    const a = q[3] * Math.PI * 2,
      e = q[4] * 2 - 1,
      h = Math.sqrt(1 - e * e);
    return [
      c[0] + (q[0] - 0.5) * 2 * tam[0] + (Math.cos(a) * h * v + dir[0]) * freio * forca,
      Math.max(0.015, c[1] + (q[1] - 0.5) * 2 * tam[1] + (e * v * 0.8 + dir[1]) * freio * forca - g * dt * dt),
      c[2] + (q[2] - 0.5) * 2 * tam[2] + (Math.sin(a) * h * v + dir[2]) * freio * forca,
    ];
  };
  return (
    <>
      <Graos n={n} luz={luz} f={(i) => ({ p: pos(S[i], 0.35 + S[i][5] * 0.75, 0.05), tam: grao * (0.35 + S[i][5] * 0.6) * (0.5 + 1.3 * Math.sqrt(u)) * Math.sqrt(forca + 0.2), a: op * Math.pow(1 - u, 1.3) * Math.min(1, dt * 14), cor: cores[i % cores.length] })} />
      <Graos n={n * 2} duro luz={luz * 1.1} f={(i) => { const q = S[i % n]; const k = i >= n ? 1.6 : 1; return { p: pos([q[k > 1 ? 1 : 0], q[2], q[k > 1 ? 0 : 1], (q[3] * 3.7 * k) % 1, q[4], q[5]], 0.7 + ((q[5] * 7 * k) % 1) * 1.1, 1.5), tam: grao * (0.008 + 0.022 * ((q[0] * 9 * k) % 1)), a: 0.95 * (1 - Math.pow(u, 3)), cor: cores[(i * 3) % cores.length] }; }} />
    </>
  );
};
// poeira parada no ar (dourada no sol, branca no escuro)
export const Poeira: React.FC<{ t: number; c: V3; tam: V3; n?: number; cor?: string; op?: number; tg?: number; seed?: number; sobe?: number }> = ({ t, c, tam, n = 160, cor = "#ffe2b0", op = 0.6, tg = 0.014, seed = 71, sobe = 0.02 }) => {
  const S = sorteio(n, seed);
  return (
    <Graos
      n={n}
      duro
      cor={cor}
      luz={1.3}
      f={(i) => {
        const q = S[i];
        const y = (((q[1] + t * sobe * (0.5 + q[5])) % 1) + 1) % 1;
        return { p: [c[0] + (q[0] - 0.5) * tam[0] + Math.sin(t * 0.5 + q[3] * 9) * 0.12, c[1] + (y - 0.5) * tam[1], c[2] + (q[2] - 0.5) * tam[2] + Math.cos(t * 0.4 + q[4] * 9) * 0.12], tam: tg * (0.5 + q[5]), a: op * (0.4 + 0.6 * Math.abs(Math.sin(t * 1.3 + q[3] * 20))) * Math.min(1, y * 6, (1 - y) * 6) };
      }}
    />
  );
};

// ---------- corpo que vira pó / volta do pó ----------
// u: 0 = inteiro, 1 = sumiu. inv: troca o lado (usado para trocar o Caio de giz pelo de carne e osso na mesma linha).
type U = { uD: { value: number }; uY0: { value: number }; uH: { value: number }; uInv: { value: number }; uB: { value: number }; uCor: { value: THREE.Color } };
const matsPo = new Map<string, THREE.Material>();
let idn = 0;
const idm = new WeakMap<THREE.Material, number>();
const comPo = (m: THREE.Material, k: string, U: U) => {
  if (!idm.has(m)) idm.set(m, ++idn);
  const key = `${idm.get(m)}|${k}`;
  const hit = matsPo.get(key);
  if (hit) return hit;
  const n = m.clone();
  n.userData = { po: true };
  n.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, U);
    sh.vertexShader = sh.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vPoW;").replace("#include <project_vertex>", "#include <project_vertex>\n{ vec4 w0 = vec4(transformed, 1.0);\n#ifdef USE_INSTANCING\n w0 = instanceMatrix * w0;\n#endif\n vPoW = (modelMatrix * w0).xyz; }");
    sh.fragmentShader = sh.fragmentShader
      .replace(
        "#include <common>",
        `#include <common>
        varying vec3 vPoW; uniform float uD, uY0, uH, uInv, uB; uniform vec3 uCor;
        float h31(vec3 p){ p = fract(p * vec3(127.1, 311.7, 74.7)); p += dot(p, p.yzx + 19.19); return fract((p.x + p.y) * p.z); }
        float vn(vec3 p){ vec3 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f);
          return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z); }`
      )
      .replace("#include <dithering_fragment>", "#include <dithering_fragment>\n gl_FragColor.rgb += uCor * poBorda;")
      .replace(
        "#include <color_fragment>",
        `#include <color_fragment>
        float poR = vn(vPoW * 14.0) * 0.6 + vn(vPoW * 38.0) * 0.4;
        float poC = ((vPoW.y - uY0) / uH) * 0.72 + poR * 0.28;
        float poU = uD * 1.06 - 0.03;
        float poK = uInv > 0.5 ? poU - poC : poC - poU;
        if (uD > 0.001 && uInv < 0.5 && poK < 0.0) discard;
        if (uInv > 0.5 && uD < 0.999 && poK < 0.0) discard;
        float poBorda = (uD > 0.001 && uD < 0.999) ? (1.0 - smoothstep(0.0, 0.05, poK)) * 0.9 : 0.0;
        { float l = dot(diffuseColor.rgb, vec3(0.3,0.55,0.15)); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(l * 0.45 + 0.5) * vec3(0.94,0.97,1.0) * (0.85 + 0.25 * poR), uB); }`
      );
  };
  n.customProgramCacheKey = () => "po-dissolve";
  matsPo.set(key, n);
  return n;
};
const usPo = new Map<string, U>();
export const Some: React.FC<{ k: string; u: number; y0?: number; h?: number; inv?: boolean; branco?: number; cor?: string; children: React.ReactNode }> = ({ k, u, y0 = 0, h = 1.55, inv = false, branco = 0, cor = "#dff2ff", children }) => {
  const ref = useRef<THREE.Group>(null);
  if (!usPo.has(k)) usPo.set(k, { uD: { value: 0 }, uY0: { value: 0 }, uH: { value: 1 }, uInv: { value: 0 }, uB: { value: 0 }, uCor: { value: new THREE.Color() } });
  const U = usPo.get(k)!;
  U.uD.value = clamp(u);
  U.uY0.value = y0;
  U.uH.value = h;
  U.uInv.value = inv ? 1 : 0;
  U.uB.value = branco;
  U.uCor.value.set(cor);
  useLayoutEffect(() => {
    ref.current?.traverse((o) => {
      const me = o as THREE.Mesh;
      if (!me.isMesh) return;
      const atual = me.material as THREE.Material | THREE.Material[];
      const jaPo = Array.isArray(atual) ? !!atual[0].userData.po : !!atual.userData.po;
      if (!jaPo) me.userData.origPo = atual;
      const orig = me.userData.origPo as THREE.Material | THREE.Material[];
      if ((Array.isArray(orig) ? orig[0] : orig) instanceof THREE.ShaderMaterial) return;
      const troca = (m: THREE.Material) => {
        const n = comPo(m, k, U) as THREE.MeshStandardMaterial;
        const s = m as THREE.MeshStandardMaterial;
        if (n.map !== s.map) {
          n.map = s.map;
          n.needsUpdate = true;
        }
        if (s.color && n.color) n.color.copy(s.color);
        return n;
      };
      me.material = Array.isArray(orig) ? orig.map(troca) : troca(orig);
      if (u > 0.4 && !inv) me.castShadow = false;
    });
  });
  if (!inv && u >= 1) return null;
  if (inv && u <= 0) return null;
  return <group ref={ref}>{children}</group>;
};

// ---------- pedaço de giz ----------
export const Giz: React.FC<{ cor?: string; esc?: number; quebrado?: boolean; luz?: number }> = ({ cor = "#f6f8fa", esc = 1, quebrado = false, luz = 0 }) => (
  <group scale={esc}>
    <mesh castShadow rotation={[0, 0, Math.PI / 2]}>
      <cylinderGeometry args={[0.013, 0.016, quebrado ? 0.05 : 0.1, 14]} />
      <meshStandardMaterial color={cor} roughness={0.95} emissive={cor} emissiveIntensity={luz} />
    </mesh>
  </group>
);

// ---------- o vazio de dentro do quadro ----------
export const Vazio: React.FC<{ t: number; p: V3; tam: V3; forca?: number }> = ({ t, p, tam, forca = 1 }) => {
  const mat = useMemo(
    () =>
      new THREE.ShaderMaterial({
        side: THREE.BackSide,
        uniforms: { t: { value: 0 }, f: { value: 1 } },
        vertexShader: "varying vec3 vP; void main(){ vP = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }",
        fragmentShader: `varying vec3 vP; uniform float t,f;
        float h(vec2 p){ return fract(sin(dot(p, vec2(41.3,289.1))) * 43758.5); }
        float n(vec2 p){ vec2 i=floor(p), g=fract(p); g=g*g*(3.0-2.0*g); return mix(mix(h(i),h(i+vec2(1,0)),g.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),g.x),g.y); }
        void main(){ vec3 d = normalize(vP); float r = length(d.xy); float a = atan(d.y, d.x);
          float s = a * 1.2732 + r * 5.0 - t * 1.1;
          float k = n(vec2(s * 2.0, r * 7.0 + t * 0.7)) * 0.6 + n(vec2(s * 5.0, r * 15.0 + t)) * 0.4;
          float risco = smoothstep(0.62, 0.78, k);
          vec3 c = mix(vec3(0.002,0.014,0.013), vec3(0.02,0.19,0.16), smoothstep(0.1, 0.95, r) * k * 1.4);
          c += vec3(0.42,1.0,0.82) * risco * smoothstep(0.12, 0.8, r) * 0.65;
          c += vec3(0.25,0.9,0.7) * pow(max(0.0, 1.0 - r * 1.6), 3.0) * 0.25;
          gl_FragColor = vec4(c * f, 1.0); }`,
      }),
    []
  );
  mat.uniforms.t.value = t;
  mat.uniforms.f.value = forca;
  return (
    <mesh position={p} scale={tam} material={mat}>
      <sphereGeometry args={[1, 48, 32]} />
    </mesh>
  );
};
