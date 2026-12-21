// Base do motor 3D: renderizador, pós (desfoque de foco + grade de cor de filme), texturas pintadas,
// contorno fino (casco invertido), easing e chaves de animação.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

export { THREE };

// ---------- números ----------
export const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const suave = (t) => { t = clamp(t, 0, 1); return t * t * t * (t * (t * 6 - 15) + 10); };
export const saida = (t) => 1 - Math.pow(1 - clamp(t, 0, 1), 3);
export const entrada = (t) => Math.pow(clamp(t, 0, 1), 3);
export const estouro = (t) => { t = clamp(t, 0, 1); const c = 1.7; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
export function rnd(seed) { let s = seed >>> 0 || 1; return () => { s ^= s << 13; s ^= s >>> 17; s ^= s << 5; return ((s >>> 0) % 100000) / 100000; }; }

// chave: lista [[t, valor], ...] → valor interpolado (número, array ou objeto plano de números)
export function chave(lista, t, ease = suave) {
  if (t <= lista[0][0]) return lista[0][1];
  for (let i = 1; i < lista.length; i++) {
    const [t1, v1] = lista[i];
    if (t <= t1) {
      const [t0, v0] = lista[i - 1];
      const u = (lista[i][2] || ease)((t - t0) / (t1 - t0 || 1));
      return mistura(v0, v1, u);
    }
  }
  return lista[lista.length - 1][1];
}
export function mistura(a, b, u) {
  if (typeof a === 'number') return lerp(a, b, u);
  if (Array.isArray(a)) return a.map((x, i) => mistura(x, b[i], u));
  if (a && typeof a === 'object') { const o = {}; for (const k in a) o[k] = k in b ? mistura(a[k], b[k], u) : a[k]; for (const k in b) if (!(k in a)) o[k] = b[k]; return o; }
  return u < 0.5 ? a : b;
}

// ---------- cor ----------
export function escurecer(hex, f = 0.55, mat = 0) {
  const c = new THREE.Color(hex); const hsl = {}; c.getHSL(hsl);
  c.setHSL(hsl.h, clamp(hsl.s * (1 + mat), 0, 1), hsl.l * f); return c;
}

// ---------- texturas pintadas (canvas) ----------
export function canvasTex(w, h, desenhar, repetir) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const x = c.getContext('2d'); desenhar(x, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  if (repetir) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repetir[0], repetir[1]); }
  t.userData.canvas = c; t.userData.ctx = x;
  return t;
}
// grão pintado: manchas suaves + pontinhos, tudo em volta da cor base
export function pintar(x, w, h, cor, op = {}) {
  const r = rnd(op.semente ?? 7);
  x.fillStyle = cor; x.fillRect(0, 0, w, h);
  const base = new THREE.Color(cor);
  const tom = (f) => { const c = base.clone().multiplyScalar(f); return `rgb(${c.r * 255 | 0},${c.g * 255 | 0},${c.b * 255 | 0})`; };
  const n = op.manchas ?? 40;
  for (let i = 0; i < n; i++) {
    const rr = (op.tamMancha ?? 0.12) * w * (0.4 + r()), px = r() * w, py = r() * h;
    const g = x.createRadialGradient(px, py, 0, px, py, rr);
    const f = 1 + (r() - 0.5) * (op.forcaMancha ?? 0.18);
    g.addColorStop(0, tom(f)); g.addColorStop(1, 'rgba(0,0,0,0)');
    x.globalAlpha = 0.5; x.fillStyle = g;
    for (const dx of [-w, 0, w]) for (const dy of [-h, 0, h]) {
      if (px + dx + rr < 0 || px + dx - rr > w || py + dy + rr < 0 || py + dy - rr > h) continue;
      x.save(); x.translate(dx, dy); x.fillRect(px - rr, py - rr, rr * 2, rr * 2); x.restore();
    }
  }
  x.globalAlpha = 1;
  const p = op.pontos ?? (w * h) / 300;
  for (let i = 0; i < p; i++) { x.fillStyle = tom(1 + (r() - 0.5) * (op.forcaPonto ?? 0.16)); x.fillRect(r() * w, r() * h, 1 + r() * 2, 1 + r() * 2); }
  // pinceladas
  for (let i = 0; i < (op.pinceladas ?? 0); i++) {
    x.strokeStyle = tom(1 + (r() - 0.5) * 0.12); x.globalAlpha = 0.5; x.lineWidth = 2 + r() * 4;
    const y = r() * h, x0 = r() * w; x.beginPath(); x.moveTo(x0, y); x.quadraticCurveTo(x0 + 40, y + (r() - 0.5) * 20, x0 + 60 + r() * 80, y + (r() - 0.5) * 10); x.stroke();
  }
  x.globalAlpha = 1;
}

// ---------- materiais ----------
// "Pintado": luz difusa suave (sem brilho), cor com textura de grão
export function matPintado(cor, op = {}) {
  const tex = op.mapa ?? canvasTex(op.texW ?? 256, op.texH ?? 256, (x, w, h) => { pintar(x, w, h, cor, op); op.extra?.(x, w, h); }, op.repetir);
  const m = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.92, metalness: 0, side: op.lados ?? THREE.FrontSide, transparent: !!op.transparente, alphaTest: op.alphaTest ?? 0 });
  if (op.emissivo) { m.emissive = new THREE.Color(op.emissivo); m.emissiveIntensity = op.emissivoForca ?? 1; }
  return m;
}

// ---------- contorno (casco invertido com espessura em espaço de tela) ----------
const cascos = new Map();
export function matContorno(cor, esp = 1) {
  const k = cor + ':' + esp;
  if (cascos.has(k)) return cascos.get(k);
  const m = new THREE.ShaderMaterial({
    uniforms: { cor: { value: new THREE.Color(cor) }, esp: { value: esp } },
    vertexShader: `uniform float esp;
      #include <common>
      #include <skinning_pars_vertex>
      void main(){
        vec4 mv = modelViewMatrix * vec4(position,1.0);
        vec3 n = normalize(normalMatrix * normal);
        float d = -mv.z;
        mv.xyz += n * esp * 0.0016 * clamp(d, 0.6, 9.0);
        gl_Position = projectionMatrix * mv;
      }`,
    fragmentShader: `uniform vec3 cor; void main(){ gl_FragColor = vec4(cor,1.0);
      #include <colorspace_fragment>
    }`,
    side: THREE.BackSide,
  });
  cascos.set(k, m); return m;
}
export function comContorno(mesh, cor, esp = 1) {
  const h = new THREE.Mesh(mesh.geometry, matContorno(cor, esp));
  h.name = 'contorno'; h.userData.contorno = true; h.castShadow = false; h.receiveShadow = false;
  mesh.add(h); return mesh;
}

// ---------- palco: renderizador + composição final num canvas 2D (pra legenda e grafismos por cima) ----------
export function criarPalco({ largura, altura }) {
  const r = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
  r.setPixelRatio(1); r.setSize(largura, altura);
  r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
  r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.0;
  r.outputColorSpace = THREE.SRGBColorSpace;
  const final = document.createElement('canvas'); final.width = largura; final.height = altura; document.body.appendChild(final);
  const fctx = final.getContext('2d');
  const cena = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(35, largura / altura, 0.05, 200);
  const comp = new EffectComposer(r);
  comp.setPixelRatio(1); comp.setSize(largura, altura);
  comp.addPass(new RenderPass(cena, cam));
  const bokeh = new BokehPass(cena, cam, { focus: 4, aperture: 0.0025, maxblur: 0.012 });
  comp.addPass(bokeh);
  comp.addPass(new OutputPass());
  const grade = new ShaderPass(GRADE);
  comp.addPass(grade);
  return {
    r, cena, cam, comp, bokeh, grade, final, fctx, largura, altura,
    render(op = {}) {
      bokeh.enabled = (op.abertura ?? 0) > 0;
      if (bokeh.enabled) {
        bokeh.uniforms.focus.value = op.foco ?? 4;
        bokeh.uniforms.aperture.value = op.abertura;
        bokeh.uniforms.maxblur.value = op.maxDesfoque ?? 0.012;
      }
      grade.uniforms.quadro.value = op.quadro ?? 0;
      grade.uniforms.vinheta.value = op.vinheta ?? 0.55;
      grade.uniforms.flash.value = op.flash ?? 0;
      grade.uniforms.quente.value = op.quente ?? 1;
      comp.render();
      fctx.clearRect(0, 0, largura, altura);
      fctx.drawImage(r.domElement, 0, 0);
    },
  };
}

// grade de cor "de filme": pretos levantados pro azul-petróleo, médios quentes, saturação contida, vinheta, grão
const GRADE = {
  uniforms: { tDiffuse: { value: null }, quadro: { value: 0 }, vinheta: { value: 0.55 }, flash: { value: 0 }, quente: { value: 1 } },
  vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
  fragmentShader: `uniform sampler2D tDiffuse; uniform float quadro, vinheta, flash, quente; varying vec2 vUv;
    float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233))) * 43758.5453); }
    void main(){
      vec3 c = texture2D(tDiffuse, vUv).rgb;
      float l = dot(c, vec3(0.299,0.587,0.114));
      // saturação contida
      c = mix(vec3(l), c, 0.88);
      // sombras pro azul-petróleo, luzes pro âmbar
      vec3 somb = vec3(0.11,0.17,0.21), luz = vec3(1.04,0.97,0.84);
      c = mix(c, c * luz, quente * smoothstep(0.25, 0.9, l));
      c = c * (1.0 - 0.10) + somb * 0.10 * (1.0 - l);
      // pretos levantados (filme)
      c = 0.035 + c * 0.955;
      // vinheta
      vec2 d = vUv - 0.5; d.x *= 0.75;
      c *= 1.0 - vinheta * smoothstep(0.18, 0.62, length(d));
      // grão
      c += (h(vUv * vec2(1080.0,1920.0) + quadro * 1.37) - 0.5) * 0.035;
      c = mix(c, vec3(1.0), flash);
      gl_FragColor = vec4(c, 1.0);
    }`,
};

// ---------- tubo afinando ao longo de uma curva (chifres, mechas) ----------
export function tuboAfinado(curva, raio, segs = 32, lados = 12) {
  const fr = curva.computeFrenetFrames(segs, false);
  const pos = [], uv = [], idx = [];
  for (let i = 0; i <= segs; i++) {
    const t = i / segs, p = curva.getPointAt(t), rr = typeof raio === 'function' ? raio(t) : raio;
    const N = fr.normals[i], B = fr.binormals[i];
    for (let j = 0; j <= lados; j++) {
      const a = (j / lados) * Math.PI * 2, cx = Math.cos(a), sy = Math.sin(a);
      pos.push(p.x + rr * (cx * N.x + sy * B.x), p.y + rr * (cx * N.y + sy * B.y), p.z + rr * (cx * N.z + sy * B.z));
      uv.push(j / lados, t);
    }
  }
  for (let i = 0; i < segs; i++) for (let j = 0; j < lados; j++) {
    const a = i * (lados + 1) + j, b = a + lados + 1;
    idx.push(a, b, a + 1, b, b + 1, a + 1);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(idx); g.computeVertexNormals();
  return g;
}
