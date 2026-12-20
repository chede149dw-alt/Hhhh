// Fumaça / névoa em "puffs": quads instanciados sempre virados para a câmera (sem limite de tamanho de ponto).
// Tudo determinístico a partir do quadro.
import * as THREE from "three";
import React, { useMemo } from "react";
import { rng } from "./util";

let _tex: THREE.Texture | null = null;
function puffTex() {
  if (_tex) return _tex;
  const S = 128;
  const c = document.createElement("canvas");
  c.width = c.height = S;
  const ctx = c.getContext("2d")!;
  const r = rng(5);
  // várias bolinhas macias sobrepostas = borda irregular de nuvem
  for (let i = 0; i < 14; i++) {
    const a = r() * Math.PI * 2;
    const d = r() * S * 0.18;
    const x = S / 2 + Math.cos(a) * d,
      y = S / 2 + Math.sin(a) * d;
    const rad = S * (0.2 + r() * 0.16);
    const g = ctx.createRadialGradient(x, y, 0, x, y, rad);
    g.addColorStop(0, "rgba(255,255,255,0.32)");
    g.addColorStop(0.6, "rgba(255,255,255,0.12)");
    g.addColorStop(1, "rgba(255,255,255,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, S, S);
  }
  _tex = new THREE.CanvasTexture(c);
  return _tex;
}

const vert = `
attribute vec3 aPos; attribute float aSize; attribute float aAlpha; attribute float aRot;
varying vec2 vUv; varying float vA; varying float vFog;
void main(){
  vUv = uv; vA = aAlpha;
  vec4 mv = viewMatrix * vec4(aPos, 1.0);
  float c = cos(aRot), s = sin(aRot);
  vec2 p = vec2(c*position.x - s*position.y, s*position.x + c*position.y) * aSize;
  mv.xy += p;
  vFog = -mv.z;
  gl_Position = projectionMatrix * mv;
}`;
const frag = `
uniform sampler2D tex; uniform vec3 cor; uniform float opac; uniform vec3 fogColor; uniform float fogNear; uniform float fogFar; uniform float fogDensity; uniform int fogMode;
varying vec2 vUv; varying float vA; varying float vFog;
void main(){
  float a = texture2D(tex, vUv).a * vA * opac;
  if (a < 0.002) discard;
  vec3 c = cor;
  float f = 0.0;
  if (fogMode == 1) f = smoothstep(fogNear, fogFar, vFog);
  if (fogMode == 2) f = 1.0 - exp(-fogDensity*fogDensity*vFog*vFog);
  c = mix(c, fogColor, f*0.85);
  gl_FragColor = vec4(c, a);
  #include <colorspace_fragment>
}`;

export type ModoFumaca =
  | { tipo: "jato"; origem: THREE.Vector3; dir: THREE.Vector3; vel: number; abre: number; vida: number; sobe?: number; vento?: THREE.Vector3 }
  | { tipo: "deriva"; centro: THREE.Vector3; tam: THREE.Vector3; vel?: number }
  | { tipo: "vortice"; centro: THREE.Vector3; raio: number; altura: number; voltas: number; vida: number; alvo?: THREE.Vector3 };

export const Fumaca: React.FC<{
  t: number; // segundos
  modo: ModoFumaca;
  n?: number;
  tamanho?: [number, number]; // tamanho no começo/fim da vida (m)
  cor?: string;
  opacidade?: number;
  seed?: number;
  aditivo?: boolean;
  intensidade?: number; // 0..1 multiplica a quantidade visível
  ordem?: number;
}> = ({ t, modo, n = 80, tamanho = [1, 4], cor = "#c9c9c9", opacidade = 0.7, seed = 3, aditivo = false, intensidade = 1, ordem = 0 }) => {
  const { geo, mat, base } = useMemo(() => {
    const plane = new THREE.PlaneGeometry(1, 1);
    const geo = new THREE.InstancedBufferGeometry();
    geo.index = plane.index;
    geo.setAttribute("position", plane.getAttribute("position"));
    geo.setAttribute("uv", plane.getAttribute("uv"));
    geo.setAttribute("aPos", new THREE.InstancedBufferAttribute(new Float32Array(n * 3), 3));
    geo.setAttribute("aSize", new THREE.InstancedBufferAttribute(new Float32Array(n), 1));
    geo.setAttribute("aAlpha", new THREE.InstancedBufferAttribute(new Float32Array(n), 1));
    geo.setAttribute("aRot", new THREE.InstancedBufferAttribute(new Float32Array(n), 1));
    geo.instanceCount = n;
    const mat = new THREE.ShaderMaterial({
      vertexShader: vert,
      fragmentShader: frag,
      transparent: true,
      depthWrite: false,
      fog: true,
      blending: aditivo ? THREE.AdditiveBlending : THREE.NormalBlending,
      uniforms: THREE.UniformsUtils.merge([
        THREE.UniformsLib.fog,
        { tex: { value: null }, cor: { value: new THREE.Color() }, opac: { value: 1 }, fogMode: { value: 0 } },
      ]),
    });
    mat.uniforms.tex.value = puffTex();
    const r = rng(seed);
    const base = Array.from({ length: n }, () => ({ a: r(), b: r(), c: r(), d: r(), ph: r() }));
    return { geo, mat, base };
  }, [n, seed, aditivo]);
  mat.uniforms.cor.value.set(cor);
  mat.uniforms.opac.value = opacidade;
  const P = geo.getAttribute("aPos") as THREE.InstancedBufferAttribute;
  const Sz = geo.getAttribute("aSize") as THREE.InstancedBufferAttribute;
  const A = geo.getAttribute("aAlpha") as THREE.InstancedBufferAttribute;
  const R = geo.getAttribute("aRot") as THREE.InstancedBufferAttribute;
  const tmp = new THREE.Vector3();
  base.forEach((b, i) => {
    let alpha = 1,
      size = tamanho[0];
    const vis = i / n < intensidade ? 1 : 0;
    if (modo.tipo === "jato") {
      const age = ((t / modo.vida + b.ph) % 1 + 1) % 1; // 0..1
      const dist = age * modo.vel * modo.vida;
      const sp = new THREE.Vector3((b.a - 0.5) * 2, (b.b - 0.5) * 2, (b.c - 0.5) * 2).multiplyScalar(modo.abre * age);
      tmp.copy(modo.origem).addScaledVector(modo.dir, dist).add(sp);
      tmp.y += (modo.sobe ?? 0) * age * age * modo.vida;
      if (modo.vento) tmp.addScaledVector(modo.vento, age * age * modo.vida);
      size = THREE.MathUtils.lerp(tamanho[0], tamanho[1], Math.sqrt(age));
      alpha = Math.min(1, age * 6) * Math.pow(1 - age, 1.3);
    } else if (modo.tipo === "deriva") {
      const v = modo.vel ?? 0.3;
      const x = (((b.a + t * v * 0.02 * (0.5 + b.d)) % 1) + 1) % 1;
      tmp.set(modo.centro.x + (x - 0.5) * modo.tam.x, modo.centro.y + (b.b - 0.5) * modo.tam.y + Math.sin(t * 0.3 + b.ph * 6) * 0.3, modo.centro.z + (b.c - 0.5) * modo.tam.z);
      size = THREE.MathUtils.lerp(tamanho[0], tamanho[1], b.d);
      alpha = Math.sin(x * Math.PI); // some nas bordas
    } else {
      const age = ((t / modo.vida + b.ph) % 1 + 1) % 1;
      const k = Math.pow(age, 1.6);
      const ang = b.a * Math.PI * 2 + k * modo.voltas * Math.PI * 2;
      const rr = modo.raio * (1 - k) * (0.7 + b.b * 0.5);
      const alvo = modo.alvo ?? modo.centro;
      tmp.set(modo.centro.x + Math.cos(ang) * rr, modo.centro.y + (b.c - 0.3) * modo.altura * (1 - k), modo.centro.z + Math.sin(ang) * rr);
      tmp.lerp(alvo, Math.pow(k, 3));
      size = THREE.MathUtils.lerp(tamanho[1], tamanho[0], k);
      alpha = Math.min(1, age * 5) * (1 - Math.pow(age, 4));
    }
    P.setXYZ(i, tmp.x, tmp.y, tmp.z);
    Sz.setX(i, size * vis);
    A.setX(i, alpha * vis);
    R.setX(i, b.d * 6.28 + t * (b.a - 0.5) * 0.4);
  });
  P.needsUpdate = Sz.needsUpdate = A.needsUpdate = R.needsUpdate = true;
  return <mesh geometry={geo} material={mat} frustumCulled={false} renderOrder={ordem} onBeforeRender={(gl, scene) => {
    const f = scene.fog as THREE.Fog | THREE.FogExp2 | null;
    if (!f) mat.uniforms.fogMode.value = 0;
    else {
      mat.uniforms.fogColor.value.copy(f.color);
      if ((f as THREE.FogExp2).isFogExp2) {
        mat.uniforms.fogMode.value = 2;
        mat.uniforms.fogDensity.value = (f as THREE.FogExp2).density;
      } else {
        mat.uniforms.fogMode.value = 1;
        mat.uniforms.fogNear.value = (f as THREE.Fog).near;
        mat.uniforms.fogFar.value = (f as THREE.Fog).far;
      }
    }
  }} />;
};
