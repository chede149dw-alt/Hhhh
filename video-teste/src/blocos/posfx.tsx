import React, { useMemo } from "react";
import * as THREE from "three";
import { useFrame, useThree } from "@react-three/fiber";

// Pós-processamento próprio (funciona no render do Remotion, sem GPU):
// cena em HDR → brilho + raios de luz volumétricos (meia/quarta resolução)
// → composição com profundidade de campo, bloom, tonemap ACES, gradação, vinheta e grão.

const VERT = /* glsl */ `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }`;

const LIN = /* glsl */ `
uniform float near; uniform float far;
float linear(float d){ float z = d * 2.0 - 1.0; return 2.0 * near * far / (far + near - z * (far - near)); }
`;

// 1) partes claras + raios de luz (radial blur a partir do sol, usando o "céu" distante como fonte)
const FRAG_RAIOS = /* glsl */ `
varying vec2 vUv;
uniform sampler2D tCor; uniform sampler2D tProf;
uniform vec2 sol; uniform float limiar; uniform float forcaRaios; uniform vec3 corRaios;
${LIN}
float fonte(vec2 p){
  if (p.x < 0.0 || p.x > 1.0 || p.y < 0.0 || p.y > 1.0) return 0.0;
  float l = linear(texture2D(tProf, p).x);
  return smoothstep(14.0, 28.0, l);
}
void main(){
  vec3 c = texture2D(tCor, vUv).rgb;
  vec3 claro = max(c - vec3(limiar), 0.0);
  vec2 dir = vUv - sol;
  float acc = 0.0; float dec = 1.0; float tot = 0.0;
  for (int i = 0; i < 48; i++) {
    float t = float(i) / 48.0;
    acc += fonte(vUv - dir * t * 0.92) * dec;
    tot += dec;
    dec *= 0.965;
  }
  float raios = acc / tot;
  float perto = 1.0 - smoothstep(0.0, 1.3, length(dir * vec2(0.5625, 1.0)));
  gl_FragColor = vec4(claro + corRaios * raios * forcaRaios * (0.2 + perto), 1.0);
}`;

// 2) desfoque gaussiano separável
const FRAG_BLUR = /* glsl */ `
varying vec2 vUv; uniform sampler2D t; uniform vec2 passo;
void main(){
  vec3 c = texture2D(t, vUv).rgb * 0.227027;
  c += texture2D(t, vUv + passo * 1.384615).rgb * 0.316216;
  c += texture2D(t, vUv - passo * 1.384615).rgb * 0.316216;
  c += texture2D(t, vUv + passo * 3.230769).rgb * 0.070270;
  c += texture2D(t, vUv - passo * 3.230769).rgb * 0.070270;
  gl_FragColor = vec4(c, 1.0);
}`;

// 3) composição final
const FRAG_FINAL = /* glsl */ `
varying vec2 vUv;
uniform sampler2D tCor; uniform sampler2D tProf; uniform sampler2D tBrilho;
uniform vec2 res; uniform float foco; uniform float bokeh; uniform float brilho;
uniform float exposicao; uniform float quadro; uniform float vinheta;
${LIN}
float coc(float l){ return clamp(abs(l - foco) / (foco * 0.55 + 0.4), 0.0, 1.0); }
vec3 aces(vec3 x){ return clamp((x * (2.51 * x + 0.03)) / (x * (2.43 * x + 0.59) + 0.14), 0.0, 1.0); }
float hash(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
void main(){
  float l0 = linear(texture2D(tProf, vUv).x);
  float c0 = coc(l0);
  vec3 soma = texture2D(tCor, vUv).rgb; float peso = 1.0;
  float R = bokeh;
  if (R > 0.5) {
    for (int i = 1; i < 40; i++) {
      float fi = float(i);
      float r = sqrt(fi / 40.0) * R;
      float a = fi * 2.39996;
      vec2 o = vec2(cos(a), sin(a)) * r / res;
      vec2 p = vUv + o;
      float ls = linear(texture2D(tProf, p).x);
      float cs = coc(ls);
      // pega a amostra se ela (ou o pixel atual) estiver desfocada o bastante para alcançar este raio
      float alcance = max(cs, ls < l0 ? cs : c0) * R;
      float w = smoothstep(r - 1.0, r + 0.5, alcance);
      soma += texture2D(tCor, p).rgb * w; peso += w;
    }
  }
  vec3 cor = soma / peso;
  cor += texture2D(tBrilho, vUv).rgb * brilho;
  cor = aces(cor * exposicao);
  cor = pow(cor, vec3(1.0 / 2.2));
  // gradação: sombras quentes, contraste leve
  cor = mix(cor, cor * cor * (3.0 - 2.0 * cor), 0.22);
  cor *= vec3(1.04, 1.0, 0.94);
  // vinheta
  vec2 q = (vUv - 0.5) * vec2(0.75, 1.0);
  cor *= 1.0 - vinheta * smoothstep(0.25, 0.75, length(q));
  // grão de filme
  cor += (hash(vUv * res + quadro) - 0.5) * 0.035;
  gl_FragColor = vec4(cor, 1.0);
}`;

export type PosFXProps = {
  foco: number; // distância de foco (mundo)
  bokeh: number; // raio máximo do desfoque, em px na resolução final
  sol: THREE.Vector3; // posição do sol no mundo (origem dos raios)
  forcaRaios?: number;
  brilho?: number;
  exposicao?: number;
  quadro: number;
};

export const PosFX: React.FC<PosFXProps> = ({ foco, bokeh, sol, forcaRaios = 0.9, brilho = 0.8, exposicao = 1.0, quadro }) => {
  const { size, gl } = useThree();
  const dpr = gl.getPixelRatio();
  const W = Math.round(size.width * dpr);
  const H = Math.round(size.height * dpr);

  const alvos = useMemo(() => {
    const prof = new THREE.DepthTexture(W, H);
    prof.type = THREE.UnsignedIntType;
    const cena = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4, depthTexture: prof });
    const q = { type: THREE.HalfFloatType, depthBuffer: false };
    const a = new THREE.WebGLRenderTarget(Math.round(W / 4), Math.round(H / 4), q);
    const b = new THREE.WebGLRenderTarget(Math.round(W / 4), Math.round(H / 4), q);
    return { cena, prof, a, b };
  }, [W, H]);

  const passes = useMemo(() => {
    const mk = (frag: string, uniforms: Record<string, THREE.IUniform>) => {
      const mat = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: frag, uniforms, depthTest: false, depthWrite: false });
      const cena = new THREE.Scene();
      const m = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), mat);
      m.frustumCulled = false;
      cena.add(m);
      return { mat, cena };
    };
    return {
      raios: mk(FRAG_RAIOS, {
        tCor: { value: null }, tProf: { value: null }, sol: { value: new THREE.Vector2() }, limiar: { value: 1.0 },
        forcaRaios: { value: 1 }, corRaios: { value: new THREE.Color("#FFB566") }, near: { value: 0.1 }, far: { value: 80 },
      }),
      blur: mk(FRAG_BLUR, { t: { value: null }, passo: { value: new THREE.Vector2() } }),
      final: mk(FRAG_FINAL, {
        tCor: { value: null }, tProf: { value: null }, tBrilho: { value: null }, res: { value: new THREE.Vector2(W, H) },
        foco: { value: 3 }, bokeh: { value: 4 }, brilho: { value: 1 }, exposicao: { value: 1 }, quadro: { value: 0 },
        vinheta: { value: 0.55 }, near: { value: 0.1 }, far: { value: 80 },
      }),
    };
  }, [W, H]);

  const camOrto = useMemo(() => new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), []);
  const tmp = useMemo(() => new THREE.Vector3(), []);

  useFrame(({ scene, camera }) => {
    const cam = camera as THREE.PerspectiveCamera;
    // 1. cena em HDR
    gl.setRenderTarget(alvos.cena);
    gl.clear();
    gl.render(scene, cam);

    // posição do sol na tela (pode ficar fora do quadro; os raios ainda "vazam")
    tmp.copy(sol).project(cam);
    const atras = tmp.z > 1;
    const sx = atras ? 0.5 : tmp.x * 0.5 + 0.5;
    const sy = atras ? 1.4 : tmp.y * 0.5 + 0.5;

    // 2. brilho + raios em 1/4
    const r = passes.raios.mat.uniforms;
    r.tCor.value = alvos.cena.texture;
    r.tProf.value = alvos.prof;
    r.sol.value.set(sx, sy);
    r.forcaRaios.value = forcaRaios;
    r.near.value = cam.near;
    r.far.value = cam.far;
    gl.setRenderTarget(alvos.a);
    gl.render(passes.raios.cena, camOrto);

    // 3. blur (2 iterações H+V)
    const bu = passes.blur.mat.uniforms;
    for (let k = 0; k < 2; k++) {
      bu.t.value = alvos.a.texture;
      bu.passo.value.set((1 + k) / alvos.a.width, 0);
      gl.setRenderTarget(alvos.b);
      gl.render(passes.blur.cena, camOrto);
      bu.t.value = alvos.b.texture;
      bu.passo.value.set(0, (1 + k) / alvos.a.height);
      gl.setRenderTarget(alvos.a);
      gl.render(passes.blur.cena, camOrto);
    }

    // 4. composição na tela
    const f = passes.final.mat.uniforms;
    f.tCor.value = alvos.cena.texture;
    f.tProf.value = alvos.prof;
    f.tBrilho.value = alvos.a.texture;
    f.foco.value = foco;
    f.bokeh.value = bokeh * (W / 1080);
    f.brilho.value = brilho;
    f.exposicao.value = exposicao;
    f.quadro.value = quadro % 97;
    f.near.value = cam.near;
    f.far.value = cam.far;
    gl.setRenderTarget(null);
    gl.render(passes.final.cena, camOrto);
  }, 1);

  return null;
};

// Céu em degradê com halo do sol (não recebe névoa).
export const Ceu: React.FC<{ sol: THREE.Vector3 }> = ({ sol }) => {
  const mat = useMemo(
    () =>
      new THREE.ShaderMaterial({
        side: THREE.BackSide,
        depthWrite: false,
        fog: false,
        uniforms: { dirSol: { value: sol.clone().normalize() } },
        vertexShader: `varying vec3 vDir; void main(){ vDir = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
        fragmentShader: `varying vec3 vDir; uniform vec3 dirSol;
          void main(){
            float h = clamp(vDir.y, -0.2, 1.0);
            vec3 hor = vec3(1.0, 0.70, 0.40) * 1.0;
            vec3 topo = vec3(0.95, 0.55, 0.32) * 0.9;
            vec3 c = mix(hor, topo, smoothstep(0.0, 0.6, h));
            float s = max(dot(normalize(vDir), dirSol), 0.0);
            c += vec3(1.0, 0.8, 0.5) * (pow(s, 8.0) * 1.2 + pow(s, 200.0) * 6.0);
            gl_FragColor = vec4(c, 1.0);
          }`,
      }),
    [sol],
  );
  return (
    <mesh material={mat} renderOrder={-1} frustumCulled={false}>
      <sphereGeometry args={[70, 32, 16]} />
    </mesh>
  );
};
